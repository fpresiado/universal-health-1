#!/usr/bin/env python3
"""Generate the Phase 7 indexes from research/records/**/*.json.

Every index entry is derived from a record file (record id, claim id, source id).
Keyword-based indexes (symptoms, medicines, tests, treatments, emergency signs, populations)
use the dictionaries below and list only the record and claim where a term occurs in the claim text.
Outputs: research/index/*.md and research/index/index.json. Run tools/check_indexes.py afterwards.
"""
import glob
import json
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "research", "index")

SYMPTOMS = ["fever", "cough", "headache", "chest pain", "shortness of breath", "breathlessness", "rash", "vomiting",
            "diarrhoea", "diarrhea", "constipation", "pain", "fatigue", "tiredness", "dizziness", "bleeding", "swelling",
            "itching", "weight loss", "jaundice", "nausea", "palpitations", "seizure", "fainting", "blurred vision",
            "sore throat", "wheeze", "numbness", "tremor", "confusion", "low mood", "anxiety", "insomnia", "hallucination",
            "urinary frequency", "blood in urine", "blood in stool", "lump", "discharge", "hives", "blisters", "jaundice"]
TESTS = ["ECG", "electrocardiogram", "echocardiogram", "echocardiography", "blood test", "blood tests", "HbA1c", "A1C",
         "chest X-ray", "x-ray", "MRI", "CT scan", "ultrasound", "biopsy", "PSA", "mammogram", "mammography",
         "colonoscopy", "spirometry", "lung function", "urine test", "glucose test", "stool test", "endoscopy",
         "cystoscopy", "smear test", "cervical screening", "hearing test", "eye test", "dexa", "bone density", "culture"]
TREATMENTS = ["surgery", "antibiotic", "antibiotics", "antiviral", "inhaler", "physiotherapy", "cognitive behavioural therapy",
              "cognitive behavioral therapy", "CBT", "counselling", "chemotherapy", "radiotherapy", "immunotherapy",
              "dialysis", "oxygen", "rehydration", "vaccine", "vaccination", "insulin", "lifestyle changes", "exercise",
              "diet", "acupuncture", "herbal", "supplement", "transplant", "stent", "catheter"]
EMERGENCY = ["999", "911", "112", "119", "111", "A&E", "emergency", "call an ambulance", "urgent"]
POPULATIONS = {"infants and babies": r"\b(infant|infants|baby|babies|newborn)\b",
               "children": r"\b(child|children|paediatric|pediatric|toddler)\b",
               "adolescents": r"\b(adolescent|teenager|teen)\b",
               "pregnancy": r"\bpregnan\w*",
               "breastfeeding": r"breastfe\w*|breast milk|lactat\w*",
               "older adults": r"\b(older|over 65|aged 65|elderly|geriatric|ageing)\b",
               "women": r"\b(women|woman|female)\b",
               "men": r"\b(men|man|male)\b"}
MED_NAMES = ["aspirin", "paracetamol", "acetaminophen", "ibuprofen", "warfarin", "insulin", "metformin", "codeine",
             "morphine", "levothyroxine", "salbutamol", "adrenaline", "clomiphene", "letrozole", "medroxyprogesterone",
             "magnesium sulfate", "tranexamic acid", "spironolactone", "omeprazole", "fluoxetine", "sertraline",
             "lithium", "prednisolone", "amoxicillin", "clarithromycin", "doxycycline", "nitrofurantoin", "penicillin",
             "tamoxifen", "anti-D", "oral rehydration", "zinc", "iron", "folic acid", "vitamin D", "St John's wort",
             "ginkgo", "kava", "curcumin", "turmeric", "ginger", "melatonin", "botulinum toxin", "hydroxychloroquine"]
MED_SUFFIX = re.compile(r"\b[a-z]+(?:mab|pril|sartan|statin|prazole|oxetine|cillin|mycin|floxacin|azole|olol|dipine|"
                        r"gliptin|glutide|xaban|tinib|platin|rubicin|profen|codone)\b", re.I)


def record_files(root):
    """Committed record files (git ls-files, so uncommitted work is not counted); falls back to the working tree outside git."""
    import subprocess
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "--", "research/records"], capture_output=True, text=True, check=True).stdout.split()
        return sorted(os.path.join(root, p) for p in out if p.endswith(".json"))
    except Exception:
        return sorted(glob.glob(os.path.join(root, "research", "records", "**", "*.json"), recursive=True))


# Folder placement and duplicates, decided by agent A (D-039, D-040). Index only: no file is moved here.
# Six general medicines pages sit in traditional/ but belong in pharmacology-toxicology/ (B to git-mv them).
PROPOSED_FOLDERS = {
    "pharmacology-toxicology": "general medicines, drug safety and medication pages (future placement; see D-039)",
    "substance-use": "drug and substance use pages (future placement; no committed record yet)",
}
PROPOSED_PLACEMENT = {
    "med:drug-reactions": "pharmacology-toxicology",
    "med:drug-safety": "pharmacology-toxicology",
    "med:essential-medicines": "pharmacology-toxicology",
    "med:medication-errors": "pharmacology-toxicology",
    "med:medicines-safety-and-use": "pharmacology-toxicology",
    "med:over-the-counter-medicines": "pharmacology-toxicology",
}
# Duplicate topics: both records kept, cross-referenced, noted in research/governance/CROSS_RECORD_CONTRADICTIONS.md
DUPLICATE_PAIRS = [
    ("med:drug-use-and-addiction", "med:drug-use-and-addiction-overview", "X-12"),
    ("med:herbal-medicine", "med:herbal-medicines-safety", "X-13"),
    ("med:statins", "med:cholesterol-medicines", "X-14"),
    ("med:medication-safety-overview", "med:medicines-safety-and-use", "X-15"),
    ("med:medication-safety-overview", "med:drug-safety", "X-15"),
    ("med:complementary-and-alternative-medicine", "med:complementary-and-integrative-medicine", "X-16"),
    ("med:post-traumatic-stress-disorder-medlineplus", "med:ptsd", "X-17"),
    ("med:prostate-cancer-screening-medlineplus", "med:prostate-cancer-screening", "X-18"),
    ("med:obsessive-compulsive-disorder-medlineplus", "med:obsessive-compulsive-disorder", "X-19"),
    ("med:chronic-lymphocytic-leukaemia-medlineplus", "med:chronic-lymphocytic-leukaemia", "X-20"),
    ("med:cervical-cancer-screening-medlineplus", "med:cervical-screening", "X-21"),
    ("med:mental-disorders-medlineplus", "med:mental-disorders-overview", "X-22"),
    ("med:lead-poisoning-medlineplus", "med:lead-poisoning", "X-23"),
    ("med:eating-disorders-medlineplus", "med:eating-disorders", "X-24"),
    ("med:dementia-with-lewy-bodies", "med:lewy-body-dementia-medlineplus", "X-25"),
    ("med:lung-cancer-medlineplus", "med:lung-cancer", "X-26"),
    ("med:breast-cancer-who-factsheet", "med:breast-cancer", "X-27"),
    ("med:stroke-rehabilitation", "med:stroke-rehabilitation-medlineplus", "X-28"),
    ("med:pulmonary-embolism", "med:pulmonary-embolism-medlineplus-nhs", "X-29"),
    ("med:child-mortality-under-5", "med:children-under-five-mortality-who", "X-30"),
    ("med:anaphylaxis", "med:anaphylaxis-medlineplus-nhs", "X-31"),
    ("med:hypertension-adult", "med:hypertension-who", "X-32"),
    ("med:autism-spectrum-disorders-who", "med:autism-spectrum-disorder-medlineplus", "X-37"),
    ("med:chikungunya-who", "med:chikungunya-medlineplus", "X-38"),
    ("med:chlamydia-who", "med:chlamydia-nhs", "X-39"),
    ("med:climate-change-who", "med:climate-change-medlineplus", "X-40"),
    ("med:drinking-water-who", "med:drinking-water-medlineplus", "X-41"),
    ("med:endometriosis", "med:endometriosis-medlineplus", "X-42"),
    ("med:endometriosis", "med:endometriosis-nhs-who", "X-42"),
    ("med:endometriosis-medlineplus", "med:endometriosis-nhs-who", "X-42"),
    ("med:food-safety-who", "med:food-safety-medlineplus", "X-43"),
    ("med:hantavirus-who", "med:hantavirus-nhs", "X-44"),
    ("med:hepatitis-a-nhs-who", "med:hepatitis-a-medlineplus", "X-45"),
    ("med:infertility", "med:infertility-medlineplus", "X-46"),
    ("med:infertility", "med:infertility-who", "X-46"),
    ("med:infertility-medlineplus", "med:infertility-who", "X-46"),
    ("med:japanese-encephalitis-who", "med:japanese-encephalitis-nhs", "X-47"),
    ("med:leishmaniasis-who", "med:leishmaniasis-medlineplus", "X-48"),
    ("med:listeriosis-who", "med:listeriosis-nhs", "X-49"),
    ("med:meningitis-medlineplus", "med:meningitis", "X-50"),
    ("med:menopause", "med:menopause-medlineplus", "X-51"),
    ("med:menopause", "med:menopause-who", "X-51"),
    ("med:menopause-medlineplus", "med:menopause-who", "X-51"),
    ("med:mercury-who", "med:mercury-medlineplus", "X-52"),
    ("med:mpox-nhs-who", "med:mpox-medlineplus", "X-53"),
    ("med:patient-safety-who", "med:patient-safety-medlineplus", "X-54"),
    ("med:plague-who", "med:plague-medlineplus", "X-55"),
    ("med:radon-who", "med:radon-medlineplus", "X-56"),
    ("med:rehabilitation-who", "med:rehabilitation-medlineplus", "X-57"),
    ("med:rsv-who", "med:rsv-nhs", "X-58"),
    ("med:spinal-cord-injury-who", "med:spinal-cord-injury", "X-61"),
    ("med:abdominal-pain-medlineplus", "med:abdominal-pain-adults", "X-62"),
    ("med:addison-disease-medlineplus", "med:addisons-disease-nhs", "X-63"),
    ("med:acoustic-neuroma-medlineplus", "med:acoustic-neuroma-nhs", "X-65"),
    ("med:sickle-cell-disease-medlineplus-nhs-who", "med:sickle-cell-disease", "X-59"),
    ("med:lazy-eye-nhs", "med:amblyopia-medlineplus", "X-67"),
    ("med:bird-flu-medlineplus", "med:bird-flu-nhs", "X-76"),
    ("med:bronchitis-nhs", "med:acute-bronchitis-medlineplus", "X-93"),
    ("med:schistosomiasis-nhs", "med:schistosomiasis-who", "X-77"),
    ("med:arrhythmia-medlineplus", "med:heart-rhythm-problems-nhs", "X-78"),
    ("med:behcets-disease-nhs", "med:behcets-syndrome-medlineplus", "X-79"),
    ("med:giardia-infections-medlineplus", "med:giardiasis-nhs", "X-127"),
    ("med:group-b-strep-nhs", "med:group-b-streptococcus-who", "X-128"),
    ("med:temporal-arteritis-nhs", "med:giant-cell-arteritis-medlineplus", "X-129"),
    ("med:granulomatosis-with-polyangiitis-medlineplus", "med:granulomatosis-with-polyangiitis-nhs", "X-130"),
    ("med:guillain-barre-syndrome-medlineplus", "med:guillain-barre-nhs", "X-131"),
    ("med:hay-fever-nhs", "med:allergic-rhinitis-nhs", "X-134"),
    ("med:deep-vein-thrombosis-medlineplus", "med:deep-vein-thrombosis", "X-98"),
    ("med:fainting-medlineplus", "med:fainting", "X-99"),
    ("med:cystic-fibrosis", "med:cystic-fibrosis-medlineplus", "X-100"),
    ("med:down-syndrome-medlineplus", "med:down-syndrome", "X-101"),
    ("med:diabetes-type-1", "med:diabetes-type-1-medlineplus", "X-102"),
    ("med:diabetes-type-2", "med:diabetes-type-2-medlineplus", "X-103"),
    ("med:diphtheria", "med:diphtheria-medlineplus", "X-104"),
    ("med:cholera-medlineplus", "med:cholera", "X-105"),
    ("med:covid-19-nhs", "med:covid-19", "X-106"),
    ("med:dengue-medlineplus", "med:dengue", "X-107"),
    ("med:rubella-medlineplus-who", "med:rubella-nhs", "X-108"),
    ("med:erectile-dysfunction-nhs", "med:erectile-dysfunction", "X-109"),
    ("med:chronic-pain", "med:chronic-pain-medlineplus", "X-110"),
    ("med:cough-medlineplus", "med:cough", "X-111"),
    ("med:colonic-polyps-medlineplus", "med:bowel-polyps-nhs", "X-112"),
    ("med:coronary-artery-disease-medlineplus", "med:coronary-heart-disease-nhs", "X-113"),
    ("med:congenital-heart-disease-nhs", "med:congenital-heart-defects-medlineplus", "X-114"),
    ("med:ebola-medlineplus", "med:ebola-disease-who", "X-115"),
    ("med:ebola-virus-disease-nhs", "med:ebola-disease-who", "X-116"),
    ("med:enlarged-prostate-bph-medlineplus", "med:enlarged-prostate", "X-117"),
    ("med:fetal-alcohol-spectrum-disorder-nhs", "med:fetal-alcohol-spectrum-disorders-medlineplus", "X-118"),
    ("med:alzheimers-disease", "med:alzheimers-disease-medlineplus", "X-68"),
    ("med:alcohol-use-disorders", "med:alcohol-use-disorder-medlineplus", "X-69"),
    ("med:head-lice-and-nits-nhs", "med:head-lice-medlineplus", "X-135"),
    ("med:heart-valve-disease-nhs", "med:heart-valve-diseases-medlineplus", "X-136"),
    ("med:hidradenitis-suppurativa-medlineplus", "med:hidradenitis-suppurativa-nhs", "X-137"),
    ("med:hepatitis-b", "med:hepatitis-b-medlineplus", "X-138"),
    ("med:hepatitis-c", "med:hepatitis-c-medlineplus", "X-139"),
    ("med:hiatal-hernia-medlineplus", "med:hiatus-hernia-nhs", "X-140"),
    ("med:haemochromatosis-nhs", "med:hemochromatosis-medlineplus", "X-141"),
    ("med:haemophilia", "med:hemophilia-medlineplus", "X-142"),
    ("med:piles-haemorrhoids-nhs", "med:hemorrhoids-medlineplus", "X-143"),
    ("med:herpes-simplex-virus-who", "med:herpes-simplex-medlineplus", "X-144"),
    ("med:hypothyroidism-medlineplus", "med:hypothyroidism", "X-160"),
    ("med:hpv-medlineplus", "med:human-papillomavirus-hpv-nhs", "X-161"),
    ("med:human-papillomavirus", "med:human-papillomavirus-hpv-nhs", "X-162"),
    ("med:hyperglycemia-medlineplus", "med:high-blood-sugar-hyperglycaemia-nhs", "X-163"),
    ("med:hypoglycemia-medlineplus", "med:low-blood-sugar-hypoglycaemia-nhs", "X-164"),
    ("med:chickenpox-nhs", "med:chickenpox-medlineplus", "X-169"),
    ("med:cellulitis-medlineplus", "med:cellulitis-nhs", "X-170"),
    ("med:constipation-medlineplus", "med:constipation-nhs", "X-171"),
    ("med:jaundice-medlineplus", "med:jaundice-nhs", "X-172"),
    ("med:dystonia-medlineplus", "med:dystonia-nhs", "X-173"),
    ("med:infectious-mononucleosis-medlineplus", "med:glandular-fever-nhs", "X-174"),
    ("med:hernia-nhs", "med:hernia-medlineplus", "X-175"),
    ("med:hay-fever-medlineplus", "med:hay-fever-nhs", "X-176"),
    ("med:indoor-air-pollution-medlineplus", "med:household-air-pollution", "X-177"),
    ("med:bowel-incontinence-medlineplus", "med:bowel-incontinence-nhs", "X-178"),
    ("med:eye-injuries-nhs", "med:eye-injuries-medlineplus", "X-179"),
    ("med:liver-disease-nhs", "med:liver-diseases-medlineplus", "X-190"),
    ("med:long-covid-medlineplus-nhs", "med:post-covid-19-condition-who", "X-193"),
    ("med:low-blood-pressure-medlineplus", "med:low-blood-pressure-nhs", "X-194"),
    ("med:lyme-disease-medlineplus", "med:lyme-disease", "X-196"),
    ("med:lymphoedema-nhs", "med:lymphedema-medlineplus", "X-201"),
    ("med:malaria-medlineplus", "med:malaria", "X-204"),
    ("med:malnutrition-medlineplus-nhs", "med:malnutrition", "X-209"),
    ("med:measles-medlineplus-nhs", "med:measles", "X-215"),
    ("med:mers-nhs", "med:mers-who", "X-226"),
    ("med:obesity-medlineplus", "med:obesity-adults", "X-249"),
    ("med:guillain-barre-who", "med:guillain-barre-nhs", "X-259"),
    ("med:guillain-barre-who", "med:guillain-barre-syndrome-medlineplus", "X-260"),
    ("med:ovarian-cyst-nhs", "med:ovarian-cysts-medlineplus", "X-261"),
    ("med:chagas-disease-medlineplus", "med:chagas-disease-who", "X-262"),
    ("med:ehlers-danlos-syndrome-medlineplus", "med:ehlers-danlos-syndromes-eds-nhs", "X-275"),
    ("med:gonorrhoea-nhs", "med:gonorrhea-medlineplus", "X-276"),
    ("med:gonorrhoea-nhs", "med:gonorrhoea-who", "X-277"),
    ("med:menieres-disease-nhs", "med:menieres-disease-medlineplus", "X-285"),
    ("med:myalgic-encephalomyelitis-chronic-fatigue-syndrome-medlineplus", "med:chronic-fatigue-syndrome-nhs", "X-286"),
    ("med:norovirus-nhs", "med:norovirus-infections-medlineplus", "X-297"),
    ("med:mumps-medlineplus", "med:mumps-nhs", "X-309"),
    ("med:muscular-dystrophy-medlineplus", "med:muscular-dystrophy-nhs", "X-310"),
    ("med:myositis-medlineplus", "med:myositis-nhs", "X-311"),
    ("med:pagets-disease-bone-medlineplus", "med:pagets-disease-bone-nhs", "X-312"),
    ("med:myasthenia-gravis-medlineplus", "med:myasthenia-gravis-nhs", "X-313"),
    ("med:pelvic-inflammatory-disease-medlineplus", "med:pelvic-inflammatory-disease-nhs", "X-314"),
    ("med:peripheral-arterial-disease-medlineplus", "med:peripheral-arterial-disease-pad-nhs", "X-323"),
    ("med:stomach-ulcer-nhs", "med:peptic-ulcer-medlineplus", "X-324"),
    ("med:pneumonia", "med:pneumonia-medlineplus", "X-325"),
    ("med:pink-eye-medlineplus", "med:conjunctivitis-nhs", "X-326"),
    ("med:periods-nhs", "med:menstruation-medlineplus", "X-327"),
    ("med:prader-willi-syndrome-medlineplus", "med:prader-willi-syndrome-nhs", "X-338"),
    ("med:polymyalgia-rheumatica-medlineplus", "med:polymyalgia-rheumatica-nhs", "X-339"),
    ("med:pressure-sores-medlineplus", "med:pressure-ulcers-nhs", "X-340"),
    ("med:premenstrual-syndrome-medlineplus", "med:pms-nhs", "X-341"),
    ("med:progressive-supranuclear-palsy-medlineplus", "med:progressive-supranuclear-palsy-nhs", "X-347"),
    ("med:psoriatic-arthritis-medlineplus", "med:psoriatic-arthritis-nhs", "X-348"),
    ("med:pubic-lice-medlineplus", "med:pubic-lice-nhs", "X-349"),
    ("med:pulmonary-hypertension-medlineplus", "med:pulmonary-hypertension-nhs", "X-350"),
    ("med:rabies", "med:rabies-medlineplus", "X-356"),
    ("med:ringworm-who", "med:ringworm-nhs", "X-357"),
    ("med:raynauds-nhs", "med:raynaud-phenomenon-medlineplus", "X-358"),
    ("med:restless-legs-medlineplus", "med:restless-legs-syndrome-nhs", "X-359"),
    ("med:rickets-osteomalacia-nhs", "med:rickets-medlineplus", "X-360"),
    ("med:scars-medlineplus", "med:scars-nhs", "X-366"),
    ("med:scleroderma-medlineplus", "med:scleroderma-nhs", "X-367"),
    ("med:sarcoidosis-medlineplus", "med:sarcoidosis-nhs", "X-368"),
    ("med:sciatica-medlineplus", "med:sciatica-nhs", "X-369"),
    ("med:scoliosis-medlineplus", "med:scoliosis-nhs", "X-370"),
    ("med:salmonella-infections-medlineplus", "med:salmonella-who", "X-371"),
    ("med:shingles-medlineplus", "med:shingles-nhs", "X-374"),
    ("med:shingles-who", "med:shingles-medlineplus", "X-375"),
    ("med:shingles-who", "med:shingles-nhs", "X-376"),
    ("med:sjogrens-disease-medlineplus", "med:sjogrens-syndrome-nhs", "X-383"),
    ("med:sinusitis-medlineplus", "med:sinusitis-nhs", "X-384"),
    ("med:spina-bifida-medlineplus", "med:spina-bifida-nhs", "X-391"),
    ("med:sprains-and-strains-medlineplus", "med:sprains-and-strains-nhs", "X-397"),
    ("med:staphylococcal-infections-medlineplus", "med:staphylococcal-infections-nhs", "X-400"),
    ("med:stillbirth-medlineplus", "med:stillbirth-nhs", "X-401"),
    ("med:tooth-decay-medlineplus", "med:tooth-decay-nhs", "X-423"),
    ("med:tonsillitis-medlineplus", "med:tonsillitis-nhs", "X-425"),
    ("med:tourette-syndrome-medlineplus", "med:tourette-syndrome-nhs", "X-426"),
    ("med:trigeminal-neuralgia-medlineplus", "med:trigeminal-neuralgia-nhs", "X-427"),
    ("med:tuberculosis-medlineplus", "med:tuberculosis", "X-430"),
    ("med:ulcerative-colitis-medlineplus", "med:ulcerative-colitis-nhs", "X-432"),
    ("med:turner-syndrome-medlineplus", "med:turner-syndrome-nhs", "X-433"),
    ("med:urinary-incontinence-medlineplus", "med:urinary-incontinence-nhs", "X-435"),
    ("med:uterine-fibroids-medlineplus", "med:fibroids-nhs", "X-436"),
    ("med:temporomandibular-disorders-medlineplus", "med:temporomandibular-disorder-nhs", "X-412"),
    ("med:tendinitis-medlineplus", "med:tendonitis-nhs", "X-413"),
    ("med:varicose-veins-medlineplus", "med:varicose-veins-nhs", "X-438"),
    ("med:vaginitis-medlineplus", "med:vaginitis-nhs", "X-439"),
    ("med:vasculitis-medlineplus", "med:vasculitis-nhs", "X-440"),
    ("med:vitiligo-medlineplus", "med:vitiligo-nhs", "X-441"),
    ("med:dizziness-and-vertigo-medlineplus", "med:vertigo-nhs", "X-442"),
    ("med:warts-medlineplus", "med:warts-and-verrucas-nhs", "X-443"),
    ("med:hair-loss-medlineplus", "med:hair-loss-nhs", "X-458"),
]

# Related topics (not duplicates): cross-reference only, no claim conflict found (X-33 to X-36).
RELATED_PAIRS = [
    ("med:ambient-air-pollution-who", "med:household-air-pollution", "X-33"),
    ("med:chronic-kidney-disease", "med:kidney-disease-who", "X-34"),
    ("med:covid-19", "med:post-covid-19-condition-who", "X-35"),
    ("med:refugee-migrant-health-who", "med:refugee-migrant-mental-health-who", "X-36"),
    ("med:ischemic-stroke-medlineplus", "med:stroke-medlineplus", "X-60"),
    ("med:adrenal-gland-disorders-medlineplus", "med:addison-disease-medlineplus", "X-64"),
    ("med:acupuncture-medlineplus", "med:acupuncture-chronic-pain", "X-66"),
    ("med:alcohol-use-disorder-medlineplus", "med:alcohol-use-disorder-treatment-medlineplus", "X-70"),
    ("med:alzheimers-disease-medlineplus", "med:alzheimers-caregivers-medlineplus", "X-71"),
    ("med:abdominal-aortic-aneurysm", "med:aortic-aneurysm-medlineplus", "X-72"),
    ("med:allergic-rhinitis", "med:allergic-rhinitis-nhs", "X-73"),
    ("med:brain-aneurysm-nhs", "med:aneurysms-medlineplus", "X-74"),
    ("med:animal-diseases-medlineplus", "med:zoonoses-who", "X-75"),
    ("med:asbestos-medlineplus", "med:asbestosis-nhs", "X-80"),
    ("med:ataxia-nhs", "med:ataxia-telangiectasia-medlineplus", "X-81"),
    ("med:autosomal-dominant-polycystic-kidney-disease-nhs", "med:autosomal-recessive-polycystic-kidney-disease-nhs", "X-82"),
    ("med:bladder-stones-nhs", "med:kidney-stones", "X-83"),
    ("med:benefits-of-exercise-medlineplus", "med:exercise-for-children", "X-84"),
    ("med:arthritis-medlineplus-nhs", "med:rheumatoid-arthritis", "X-85"),
    ("med:assistive-devices-medlineplus", "med:assistive-technology-who", "X-86"),
    ("med:bowel-polyps-nhs", "med:bowel-cancer", "X-87"),
    ("med:brain-abscess-nhs", "med:abscess-medlineplus", "X-88"),
    ("med:brain-malformations-medlineplus", "med:arteriovenous-malformations-medlineplus", "X-89"),
    ("med:bone-infections-medlineplus", "med:bacterial-infections-medlineplus", "X-90"),
    ("med:breast-abscess-nhs", "med:abscess-medlineplus", "X-91"),
    ("med:blood-thinners-medlineplus", "med:blood-clots-medlineplus", "X-92"),
    ("med:broken-leg-nhs", "med:broken-hip", "X-94"),
    ("med:broken-ankle-nhs", "med:ankle-injuries-medlineplus", "X-95"),
    ("med:breast-diseases-medlineplus", "med:breast-abscess-nhs", "X-96"),
    ("med:breast-reconstruction-medlineplus", "med:breast-cancer", "X-97"),
    ("med:haemophilus-influenzae-type-b-hib-nhs", "med:haemophilus-infections-medlineplus", "X-132"),
    ("med:growth-disorders-medlineplus", "med:restricted-growth-nhs", "X-133"),
    ("med:covid-19-testing-medlineplus", "med:covid-19", "X-119"),
    ("med:cardiovascular-disease-nhs", "med:cardiovascular-diseases-overview", "X-120"),
    ("med:coronary-artery-disease-medlineplus", "med:acute-coronary-syndromes", "X-121"),
    ("med:dislocated-shoulder-medlineplus-nhs", "med:frozen-shoulder", "X-122"),
    ("med:fractures-medlineplus", "med:fragility-fractures-who", "X-123"),
    ("med:early-or-premature-menopause-nhs", "med:menopause-medlineplus", "X-124"),
    ("med:dyslexia-in-adults-nhs", "med:dyslexia-children", "X-125"),
    ("med:fever-medlineplus", "med:fever-under-5s", "X-126"),
    ("med:hernia-medlineplus", "med:umbilical-hernia-nhs", "X-145"),
    ("med:headache-medlineplus", "med:headache-disorders", "X-146"),
    ("med:heart-disease-in-women-medlineplus", "med:heart-diseases-medlineplus", "X-147"),
    ("med:heartburn-medlineplus", "med:gastro-oesophageal-reflux-disease", "X-148"),
    ("med:hearing-aids-medlineplus", "med:hearing-disorders-and-deafness-medlineplus", "X-149"),
    ("med:hepatitis", "med:hepatitis-b-medlineplus", "X-150"),
    ("med:hepatitis", "med:hepatitis-c-medlineplus", "X-151"),
    ("med:herpetic-whitlow-nhs", "med:herpes-simplex-medlineplus", "X-152"),
    ("med:how-to-lower-cholesterol-medlineplus", "med:how-to-lower-cholesterol-with-diet-medlineplus", "X-153"),
    ("med:hormone-therapy-for-menopause-medlineplus", "med:menopause-medlineplus", "X-154"),
    ("med:hiv-medlineplus", "med:hiv-and-infections-medlineplus", "X-155"),
    ("med:hiv-prep-and-pep-medlineplus", "med:hiv-medlineplus", "X-156"),
    ("med:hiv-in-women-medlineplus", "med:hiv-medlineplus", "X-157"),
    ("med:hip-replacement-medlineplus", "med:hip-injuries-and-disorders-medlineplus", "X-158"),
    ("med:hdl-good-cholesterol-medlineplus", "med:cholesterol-medlineplus", "X-159"),
    ("med:urinary-incontinence-nhs", "med:bowel-incontinence-nhs", "X-165"),
    ("med:inflammatory-bowel-disease-nhs", "med:irritable-bowel-syndrome", "X-166"),
    ("med:how-to-prevent-heart-disease-medlineplus", "med:heart-diseases-medlineplus", "X-167"),
    ("med:hyperparathyroidism-nhs", "med:hypoparathyroidism-nhs", "X-168"),
    ("med:ingrown-hairs-nhs", "med:ingrown-toenail-nhs", "X-180"),
    ("med:iron-medlineplus", "med:iron-deficiency-anaemia-adults", "X-181"),
    ("med:kidney-cysts-medlineplus", "med:autosomal-dominant-polycystic-kidney-disease-nhs", "X-182"),
    ("med:knee-replacement-medlineplus", "med:knee-injuries-and-disorders-medlineplus", "X-183"),
    ("med:joint-hypermobility-syndrome-nhs", "med:joint-disorders-medlineplus", "X-184"),
    ("med:laboratory-tests-medlineplus", "med:kidney-tests-medlineplus", "X-185"),
    ("med:ldl-bad-cholesterol-medlineplus", "med:cholesterol-medlineplus", "X-186"),
    ("med:ldl-bad-cholesterol-medlineplus", "med:hdl-good-cholesterol-medlineplus", "X-187"),
    ("med:lactose-intolerance-medlineplus-nhs", "med:food-intolerance-nhs", "X-188"),
    ("med:learning-disabilities-medlineplus-nhs", "med:developmental-disabilities-medlineplus", "X-189"),
    ("med:lichen-planus-nhs", "med:lichen-sclerosus-nhs", "X-191"),
    ("med:liver-disease-nhs", "med:alcohol-related-liver-disease-nhs", "X-192"),
    ("med:lung-diseases-medlineplus", "med:interstitial-lung-diseases-medlineplus", "X-195"),
    ("med:lymphatic-diseases-medlineplus", "med:lymphedema-medlineplus", "X-197"),
    ("med:lung-transplantation-medlineplus", "med:heart-transplantation-medlineplus", "X-198"),
    ("med:lymphatic-diseases-medlineplus", "med:lymphatic-filariasis-who", "X-199"),
    ("med:low-sperm-count-nhs", "med:infertility-medlineplus", "X-200"),
    ("med:macular-hole-nhs", "med:age-related-macular-degeneration", "X-202"),
    ("med:malabsorption-syndromes-medlineplus", "med:coeliac-disease", "X-203"),
    ("med:male-infertility-medlineplus", "med:infertility-medlineplus", "X-205"),
    ("med:low-sperm-count-nhs", "med:male-infertility-medlineplus", "X-206"),
    ("med:male-menopause-nhs", "med:menopause-medlineplus", "X-207"),
    ("med:mallet-finger-nhs", "med:finger-injuries-and-disorders-medlineplus", "X-208"),
    ("med:mammography-medlineplus", "med:breast-cancer", "X-210"),
    ("med:managed-care-medlineplus", "med:community-based-health-insurance-who", "X-211"),
    ("med:mastectomy-medlineplus", "med:breast-cancer", "X-212"),
    ("med:mastitis-nhs", "med:breast-diseases-medlineplus", "X-213"),
    ("med:mastoiditis-nhs", "med:ear-infections-medlineplus-nhs", "X-214"),
    ("med:medicaid-medlineplus", "med:managed-care-medlineplus", "X-216"),
    ("med:medical-device-safety-medlineplus", "med:patient-safety-who", "X-217"),
    ("med:medicare-medlineplus", "med:medicaid-medlineplus", "X-218"),
    ("med:meningococcal-disease-medlineplus", "med:meningitis-medlineplus", "X-219"),
    ("med:memory-medlineplus", "med:dementia", "X-220"),
    ("med:menieres-disease-medlineplus", "med:ear-disorders-medlineplus", "X-221"),
    ("med:mens-health-medlineplus", "med:male-menopause-nhs", "X-222"),
    ("med:methamphetamine-medlineplus", "med:cocaine-medlineplus", "X-223"),
    ("med:metabolic-disorders-medlineplus", "med:metabolic-syndrome-medlineplus-nhs", "X-224"),
    ("med:menstruation-medlineplus", "med:menstrual-health-who", "X-225"),
    ("med:mitral-valve-prolapse-medlineplus", "med:heart-valve-diseases-medlineplus", "X-227"),
    ("med:minerals-medlineplus", "med:b-vitamins-medlineplus", "X-228"),
    ("med:mild-cognitive-impairment-medlineplus", "med:alzheimers-disease-medlineplus", "X-229"),
    ("med:mobility-aids-medlineplus", "med:disabilities-medlineplus", "X-230"),
    ("med:mortons-neuroma-nhs", "med:foot-health-medlineplus", "X-231"),
    ("med:moles-medlineplus-nhs", "med:melanoma-skin-cancer", "X-232"),
    ("med:molds-medlineplus", "med:indoor-air-pollution-medlineplus", "X-233"),
    ("med:mood-disorders-medlineplus", "med:depression", "X-234"),
    ("med:motion-sickness-medlineplus-nhs", "med:dizziness-and-vertigo-medlineplus", "X-235"),
    ("med:mouth-disorders-medlineplus", "med:oral-thrush-nhs", "X-236"),
    ("med:mouth-disorders-medlineplus", "med:mouth-ulcers", "X-237"),
    ("med:motor-neurone-disease-nhs", "med:amyotrophic-lateral-sclerosis-medlineplus", "X-238"),
    ("med:movement-disorders-medlineplus", "med:parkinsons-disease", "X-239"),
    ("med:movement-disorders-medlineplus", "med:dystonia-medlineplus", "X-240"),
    ("med:motor-vehicle-safety-medlineplus", "med:road-traffic-injuries", "X-241"),
    ("med:mri-scans-medlineplus", "med:ct-scans-medlineplus", "X-242"),
    ("med:children-new-threats-who", "med:children-under-five-mortality-who", "X-243"),
    ("med:nose-injuries-medlineplus", "med:broken-nose-nhs", "X-244"),
    ("med:nosebleed-nhs", "med:nose-injuries-medlineplus", "X-245"),
    ("med:ozone-medlineplus", "med:air-pollution-medlineplus", "X-246"),
    ("med:pacemakers-icd-medlineplus", "med:heart-rhythm-problems-nhs", "X-247"),
    ("med:nuclear-scans-medlineplus", "med:diagnostic-imaging-medlineplus", "X-248"),
    ("med:pagets-disease-bone-medlineplus", "med:pagets-disease-nipple-nhs", "X-250"),
    ("med:nursing-homes-medlineplus", "med:dementia", "X-251"),
    ("med:nutrition-older-adults-medlineplus", "med:nutrition-medlineplus", "X-252"),
    ("med:pagets-disease-nipple-nhs", "med:breast-cancer", "X-253"),
    ("med:retinal-ocular-migraine-nhs", "med:migraine", "X-254"),
    ("med:pain-relievers-medlineplus", "med:paracetamol-overdose", "X-255"),
    ("med:pain-medlineplus", "med:chronic-pain", "X-256"),
    ("med:occupational-health-healthcare-providers-medlineplus", "med:occupational-noise-hearing", "X-257"),
    ("med:pagets-disease-bone-medlineplus", "med:osteoporosis", "X-258"),
    ("med:osteophyte-nhs", "med:osteoarthritis", "X-263"),
    ("med:overactive-bladder-medlineplus", "med:urinary-incontinence-nhs", "X-264"),
    ("med:oesophageal-atresia-nhs", "med:esophagus-disorders-medlineplus", "X-265"),
    ("med:optic-nerve-disorders-medlineplus", "med:glaucoma", "X-266"),
    ("med:older-adult-health-medlineplus", "med:older-adult-mental-health-medlineplus", "X-267"),
    ("med:organ-transplantation-medlineplus", "med:kidney-transplantation-medlineplus", "X-268"),
    ("med:ovarian-disorders-medlineplus", "med:ovarian-cancer", "X-269"),
    ("med:organ-donation-medlineplus", "med:blood-transfusion-and-donation-medlineplus", "X-270"),
    ("med:osteogenesis-imperfecta-medlineplus", "med:osteoporosis", "X-271"),
    ("med:ovarian-cysts-medlineplus", "med:polycystic-ovary-syndrome", "X-272"),
    ("med:chagas-disease-medlineplus", "med:trypanosomiasis-human-african-who", "X-273"),
    ("med:meniscus-tear-nhs", "med:cartilage-disorders-medlineplus", "X-274"),
    ("med:intestinal-obstruction-medlineplus", "med:adhesions-medlineplus", "X-278"),
    ("med:mumps-medlineplus", "med:measles-medlineplus-nhs", "X-279"),
    ("med:muscle-cramps-medlineplus", "med:leg-cramps-nhs", "X-280"),
    ("med:mucositis-nhs", "med:mouth-ulcers", "X-281"),
    ("med:multiple-system-atrophy-nhs", "med:parkinsons-disease", "X-282"),
    ("med:fire-safety-medlineplus", "med:burns-medlineplus", "X-283"),
    ("med:fire-safety-medlineplus", "med:wildfires-medlineplus-who", "X-284"),
    ("med:short-sightedness-nhs", "med:childhood-myopia-control", "X-287"),
    ("med:short-sightedness-nhs", "med:myopia-outdoor-time", "X-288"),
    ("med:narcolepsy-nhs", "med:excessive-daytime-sleepiness-hypersomnia-nhs", "X-289"),
    ("med:narcolepsy-nhs", "med:sleep-disorders-medlineplus", "X-290"),
    ("med:necrotising-fasciitis-nhs", "med:cellulitis-nhs", "X-291"),
    ("med:nausea-and-vomiting-medlineplus", "med:cyclical-vomiting-syndrome-nhs", "X-292"),
    ("med:nausea-and-vomiting-medlineplus", "med:ginger", "X-293"),
    ("med:nasal-polyps-nhs", "med:sinusitis-acute", "X-294"),
    ("med:menieres-disease-nhs", "med:labyrinthitis-nhs", "X-295"),
    ("med:nail-diseases-medlineplus", "med:fungal-nail-infection-nhs", "X-296"),
    ("med:non-allergic-rhinitis-nhs", "med:allergic-rhinitis-nhs", "X-298"),
    ("med:non-allergic-rhinitis-nhs", "med:hay-fever-nhs", "X-299"),
    ("med:noise-medlineplus", "med:occupational-noise-hearing", "X-300"),
    ("med:noise-medlineplus", "med:hearing-loss", "X-301"),
    ("med:norovirus-infections-medlineplus", "med:gastroenteritis-medlineplus", "X-302"),
    ("med:norovirus-nhs", "med:diarrhoea", "X-303"),
    ("med:neuromuscular-disorders-medlineplus", "med:motor-neurone-disease-nhs", "X-304"),
    ("med:neuromyelitis-optica-nhs", "med:multiple-sclerosis", "X-305"),
    ("med:night-terrors-nightmares-nhs", "med:sleep-disorders-medlineplus", "X-306"),
    ("med:night-terrors-nightmares-nhs", "med:sleep-paralysis-nhs", "X-307"),
    ("med:neuromuscular-disorders-medlineplus", "med:muscular-dystrophy-medlineplus", "X-308"),
    ("med:pemphigus-medlineplus", "med:pemphigus-vulgaris-nhs", "X-315"),
    ("med:pemphigus-medlineplus", "med:bullous-pemphigoid-nhs", "X-316"),
    ("med:pemphigus-vulgaris-nhs", "med:bullous-pemphigoid-nhs", "X-317"),
    ("med:parathyroid-disorders-medlineplus", "med:hyperparathyroidism-nhs", "X-318"),
    ("med:parathyroid-disorders-medlineplus", "med:hypoparathyroidism-nhs", "X-319"),
    ("med:pancreatitis-medlineplus", "med:acute-pancreatitis-nhs", "X-320"),
    ("med:pancreatitis-medlineplus", "med:chronic-pancreatitis-nhs", "X-321"),
    ("med:polyendocrine-metabolic-ovarian-syndrome-nhs", "med:polycystic-ovary-syndrome", "X-322"),
    ("med:period-pain-medlineplus", "med:menstruation-medlineplus", "X-328"),
    ("med:period-pain-medlineplus", "med:heavy-menstrual-bleeding", "X-329"),
    ("med:periods-nhs", "med:heavy-menstrual-bleeding", "X-330"),
    ("med:pmdd-nhs", "med:pms-nhs", "X-331"),
    ("med:piercing-and-tattoos-medlineplus", "med:infected-piercings-nhs", "X-332"),
    ("med:pesticides-medlineplus", "med:pesticide-residues-who", "X-333"),
    ("med:peripheral-neuropathy-nhs", "med:peripheral-nerve-disorders-medlineplus", "X-334"),
    ("med:pleurisy-nhs", "med:pleural-disorders-medlineplus", "X-335"),
    ("med:pneumococcal-infections-medlineplus", "med:pneumonia-medlineplus", "X-336"),
    ("med:pneumocystis-infections-medlineplus", "med:pneumonia-medlineplus", "X-337"),
    ("med:premenstrual-syndrome-medlineplus", "med:pmdd-nhs", "X-342"),
    ("med:polio-and-post-polio-syndrome-medlineplus", "med:poliomyelitis", "X-343"),
    ("med:post-herpetic-neuralgia-nhs", "med:shingles-who", "X-344"),
    ("med:postpartum-care-medlineplus", "med:postpartum-depression-medlineplus", "X-345"),
    ("med:prenatal-care-medlineplus", "med:prenatal-testing-medlineplus", "X-346"),
    ("med:prostate-diseases-medlineplus", "med:enlarged-prostate-bph-medlineplus", "X-351"),
    ("med:primary-ovarian-insufficiency-medlineplus", "med:early-or-premature-menopause-nhs", "X-352"),
    ("med:primary-ovarian-insufficiency-medlineplus", "med:menopause-medlineplus", "X-353"),
    ("med:puberty-medlineplus", "med:early-or-delayed-puberty-nhs", "X-354"),
    ("med:pubic-lice-medlineplus", "med:head-lice-medlineplus", "X-355"),
    ("med:reactive-arthritis-nhs", "med:infectious-arthritis-medlineplus", "X-361"),
    ("med:respiratory-syncytial-virus-infections-medlineplus", "med:respiratory-tract-infections-nhs", "X-362"),
    ("med:radiation-exposure-medlineplus", "med:radiation-emergencies", "X-363"),
    ("med:radiation-therapy-medlineplus", "med:ionizing-radiation-who", "X-364"),
    ("med:retinal-detachment-medlineplus", "med:retinal-disorders-medlineplus", "X-365"),
    ("med:keloid-scars-nhs", "med:scars-medlineplus", "X-372"),
    ("med:salivary-gland-stones-nhs", "med:salivary-gland-disorders-medlineplus", "X-373"),
    ("med:sexual-problems-in-men-medlineplus", "med:sexual-problems-in-women-medlineplus", "X-377"),
    ("med:infectious-arthritis-medlineplus", "med:septic-arthritis-nhs", "X-378"),
    ("med:frozen-shoulder", "med:shoulder-impingement-nhs", "X-379"),
    ("med:dislocated-shoulder-medlineplus-nhs", "med:shoulder-injuries-and-disorders-medlineplus", "X-380"),
    ("med:child-sexual-abuse", "med:sexual-assault-medlineplus", "X-381"),
    ("med:sinusitis-acute", "med:sinusitis-medlineplus", "X-382"),
    ("med:abscess-medlineplus", "med:skin-abscess-nhs", "X-385"),
    ("med:sinusitis-acute", "med:sinusitis-nhs", "X-386"),
    ("med:smoking-medlineplus", "med:quitting-smoking-medlineplus", "X-387"),
    ("med:smoking-and-youth-medlineplus", "med:quitting-smoking-medlineplus", "X-388"),
    ("med:smoking-and-youth-medlineplus", "med:smoking-medlineplus", "X-389"),
    ("med:sore-throat-acute", "med:sore-throat-medlineplus", "X-392"),
    ("med:sodium-medlineplus", "med:sodium-reduction-who", "X-393"),
    ("med:spinal-muscular-atrophy-medlineplus", "med:spinal-muscular-atrophy-nhs", "X-394"),
    ("med:spondylolisthesis-nhs", "med:spinal-stenosis-medlineplus", "X-395"),
    ("med:spinal-muscular-atrophy-nhs", "med:muscular-dystrophy-nhs", "X-396"),
    ("med:slipped-disc-nhs", "med:sciatica-medlineplus", "X-390"),
    ("med:sports-fitness-medlineplus", "med:exercise-and-physical-fitness-medlineplus", "X-398"),
    ("med:sports-injuries-medlineplus", "med:sprains-and-strains-medlineplus", "X-399"),
    ("med:steatotic-liver-disease-medlineplus", "med:non-alcoholic-fatty-liver-disease-nhs", "X-402"),
    ("med:strep-a-nhs", "med:streptococcal-infections-medlineplus", "X-403"),
    ("med:strep-a-nhs", "med:group-b-strep-nhs", "X-404"),
    ("med:stress-medlineplus", "med:post-traumatic-stress-disorder-medlineplus", "X-405"),
    ("med:supraventricular-tachycardia-nhs", "med:postural-tachycardia-syndrome-nhs", "X-406"),
    ("med:sun-exposure-medlineplus", "med:radiation-exposure-medlineplus", "X-407"),
    ("med:surgery-medlineplus", "med:after-surgery-medlineplus", "X-408"),
    ("med:teen-development-medlineplus", "med:teen-health-medlineplus", "X-410"),
    ("med:sunburn-nhs", "med:sun-exposure-medlineplus", "X-409"),
    ("med:tanning-medlineplus", "med:sun-exposure-medlineplus", "X-411"),
    ("med:thyroid-tests-medlineplus", "med:laboratory-tests-medlineplus", "X-418"),
    ("med:thrush-in-men-and-women-nhs", "med:oral-thrush-nhs", "X-419"),
    ("med:tick-borne-encephalitis-nhs", "med:encephalitis-medlineplus-nhs", "X-420"),
    ("med:tongue-disorders-medlineplus", "med:tongue-tie-nhs", "X-421"),
    ("med:toe-injuries-and-disorders-medlineplus", "med:ankle-injuries-medlineplus", "X-422"),
    ("med:tooth-disorders-medlineplus", "med:tooth-decay-medlineplus", "X-424"),
    ("med:trigeminal-neuralgia-medlineplus", "med:post-herpetic-neuralgia-nhs", "X-428"),
    ("med:traumatic-brain-injury-medlineplus", "med:chronic-traumatic-encephalopathy-nhs", "X-429"),
    ("med:trigger-finger-nhs", "med:finger-injuries-and-disorders-medlineplus", "X-431"),
    ("med:typhoid-fever-nhs", "med:typhus-nhs", "X-434"),
    ("med:uterine-diseases-medlineplus", "med:uterine-fibroids-medlineplus", "X-437"),
    ("med:tennis-elbow-nhs", "med:elbow-injuries-and-disorders-medlineplus", "X-417"),
    ("med:teen-sexual-health-medlineplus", "med:teen-violence-medlineplus", "X-414"),
    ("med:thoracic-outlet-syndrome-medlineplus", "med:thoracic-outlet-syndrome-nhs", "X-415"),
    ("med:tetanus-medlineplus", "med:tetanus", "X-416"),
    ("med:varicose-veins-medlineplus", "med:varicose-eczema-nhs", "X-444"),
    ("med:fever-medlineplus", "med:valley-fever-medlineplus", "X-445"),
    ("med:vaginal-diseases-medlineplus", "med:vaginal-cancer-medlineplus-nhs", "X-446"),
    ("med:vulvar-disorders-medlineplus", "med:vulvar-cancer-medlineplus", "X-447"),
    ("med:vulvar-disorders-medlineplus", "med:vaginal-diseases-medlineplus", "X-448"),
    ("med:warts-medlineplus", "med:genital-warts", "X-449"),
    ("med:vitamin-d-deficiency-medlineplus", "med:vitamin-d-medlineplus", "X-450"),
    ("med:vitamins-medlineplus", "med:b-vitamins-medlineplus", "X-451"),
    ("med:vitamin-a-medlineplus", "med:vitamin-c-medlineplus", "X-452"),
    ("med:vldl-cholesterol-medlineplus", "med:cholesterol-medlineplus", "X-453"),
    ("med:vision-impairment-and-blindness-medlineplus", "med:blindness-and-vision-impairment-who", "X-454"),
    ("med:vision-loss-nhs", "med:vision-impairment-and-blindness-medlineplus", "X-455"),
    ("med:vegetarian-diet-medlineplus", "med:healthy-diet-who", "X-456"),
    ("med:veterans-and-military-health-medlineplus", "med:veterans-and-military-family-health-medlineplus", "X-457"),
    ("med:weight-control-medlineplus", "med:obesity-medlineplus", "X-459"),
    ("med:weight-loss-surgery-medlineplus", "med:obesity-medlineplus", "X-460"),
    ("med:water-pollution-medlineplus", "med:drinking-water-medlineplus", "X-461"),
    ("med:water-safety-recreational-medlineplus", "med:water-pollution-medlineplus", "X-462"),
    ("med:wolff-parkinson-white-syndrome-nhs", "med:arrhythmia-medlineplus", "X-463"),
    ("med:wrist-injuries-and-disorders-medlineplus", "med:broken-arm-or-wrist-nhs", "X-464"),
    ("med:womens-health-medlineplus", "med:womens-health-checkup-medlineplus", "X-465"),
    ("med:yeast-infections-medlineplus", "med:oral-thrush-nhs", "X-466"),
    ("med:yeast-infections-medlineplus", "med:vaginitis-medlineplus", "X-467"),
    ("med:heel-pain-nhs", "med:plantar-fasciitis-nhs", "X-468"),
    ("med:wounds-and-injuries-medlineplus", "med:wrist-injuries-and-disorders-medlineplus", "X-469"),
]


def clean_title(t):
    return re.sub(r"^\[AI-assisted draft\]\s*", "", t).strip()


def synonyms_from_title(t):
    out = []
    for m in re.finditer(r"\(([^)]{2,160})\)", clean_title(t)):
        out.append(m.group(1).strip())
    return out


def load():
    recs = []
    for f in record_files(ROOT):
        with open(f, encoding="utf-8") as fh:
            r = json.load(fh)
        rel = os.path.relpath(f, ROOT)
        folder = rel.split(os.sep)[2]
        recs.append({"file": rel, "folder": folder, "data": r})
    return recs


def kw_hits(text, terms):
    found = []
    for t in terms:
        if re.search(r"(?<![A-Za-z])" + re.escape(t) + r"(?![A-Za-z])", text, re.I):
            found.append(t.lower())
    return found


def build():
    recs = load()
    idx = {"records": [], "conditions_az": [], "folders": defaultdict(list), "symptoms": defaultdict(list),
           "medicines": defaultdict(list), "tests": defaultdict(list), "treatments": defaultdict(list),
           "emergency_signs": defaultdict(list), "populations": defaultdict(list), "synonyms": [],
           "cross_references": []}
    by_source = defaultdict(set)
    for rec in recs:
        r = rec["data"]
        rid = r["id"]
        title = clean_title(r["title"])
        idx["records"].append({"id": rid, "file": rec["file"], "folder": rec["folder"], "title": title,
                               "claims": len(r["claims"]), "sources": len(r["sources"]),
                               "proposed_folder": PROPOSED_PLACEMENT.get(rid)})
        idx["folders"][rec["folder"]].append(rid)
        for syn in synonyms_from_title(r["title"]):
            idx["synonyms"].append({"record": rid, "term": syn})
        for s in r["sources"]:
            by_source[s["id"]].add(rid)
        for c in r["claims"]:
            txt = c["text"]
            for name, terms, key in [("symptoms", SYMPTOMS, "symptoms"), ("tests", TESTS, "tests"),
                                     ("treatments", TREATMENTS, "treatments")]:
                for h in kw_hits(txt, terms):
                    idx[key][h].append({"record": rid, "claim": c["id"]})
            meds = kw_hits(txt, MED_NAMES) + [m.group(0).lower() for m in MED_SUFFIX.finditer(txt)]
            for h in sorted(set(meds)):
                idx["medicines"][h].append({"record": rid, "claim": c["id"]})
            for h in kw_hits(txt, EMERGENCY):
                idx["emergency_signs"][h].append({"record": rid, "claim": c["id"]})
            for pop, pat in POPULATIONS.items():
                if re.search(pat, txt, re.I):
                    idx["populations"][pop].append({"record": rid, "claim": c["id"]})
    for rec in recs:
        idx["conditions_az"].append({"record": rec["data"]["id"], "title": clean_title(rec["data"]["title"]),
                                     "file": rec["file"]})
    idx["conditions_az"].sort(key=lambda x: x["title"].lower())
    # cross references: records that cite the same source id
    seen = set()
    for sid, rids in by_source.items():
        rl = sorted(rids)
        for i in range(len(rl)):
            for j in range(i + 1, len(rl)):
                key = (rl[i], rl[j])
                if key in seen:
                    continue
                seen.add(key)
                shared = sorted(s for s, r2 in by_source.items() if rl[i] in r2 and rl[j] in r2)
                idx["cross_references"].append({"a": rl[i], "b": rl[j], "shared_sources": shared})
    known = {r["id"] for r in idx["records"]}
    for a, b, ref in DUPLICATE_PAIRS:
        assert a in known and b in known, f"duplicate pair not found: {a} {b}"
        idx["cross_references"].append({"a": a, "b": b, "shared_sources": [], "reason": f"duplicate topic; both kept ({ref})"})
    for a, b, ref in RELATED_PAIRS:
        assert a in known and b in known, f"related pair not found: {a} {b}"
        idx["cross_references"].append({"a": a, "b": b, "shared_sources": [], "reason": f"related topic; cross-reference only ({ref})"})
    idx["cross_references"].sort(key=lambda x: (x["a"], x["b"]))
    return idx


def az_group(items, key):
    groups = defaultdict(list)
    for it in items:
        k = key(it)[:1].upper()
        groups[k if k.isalpha() else "#"].append(it)
    return groups


def write_md(idx):
    os.makedirs(OUT, exist_ok=True)
    def w(name, lines):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    header = ["> Generated by tools/build_indexes.py from research/records/**/*.json. Do not edit by hand. Check: tools/check_indexes.py.", ""]
    n_rec = len(idx["records"])
    # conditions A-Z
    lines = header + [f"# Conditions A-Z ({n_rec} records)", ""]
    for letter, items in sorted(az_group(idx["conditions_az"], lambda x: x["title"]).items()):
        lines.append(f"## {letter}")
        for it in items:
            lines.append(f"- {it['title']} — `{it['record']}` ({it['file']})")
        lines.append("")
    w("CONDITIONS_A_Z.md", lines)
    # folders
    lines = header + ["# Body systems and specialty folders", "", "Folders are the classification used by the records. Each folder is listed with its records.", ""]
    for folder in sorted(idx["folders"]):
        lines.append(f"## {folder} ({len(idx['folders'][folder])})")
        for rid in sorted(idx["folders"][folder]):
            lines.append(f"- `{rid}`")
        lines.append("")
    lines.append("## Placement folders (index only; agent B moved the first six files in a4cd969)")
    lines.append("")
    for pf, why in PROPOSED_FOLDERS.items():
        members = sorted(r for r, f in PROPOSED_PLACEMENT.items() if f == pf and r in {x["id"] for x in idx["records"]})
        lines.append(f"## {pf} ({len(members)} records; placement; {why})")
        for rid in members:
            where = next(x["file"] for x in idx["records"] if x["id"] == rid)
            lines.append(f"- `{rid}` (currently {where})")
        lines.append("")
    w("BODY_SYSTEMS_AND_SPECIALTIES.md", lines)
    # keyword indexes
    def term_index(fname, title, data):
        lines = header + [f"# {title}", "", "Keyword match on claim text. An entry appears only where the term occurs in a claim. Terms are listed alphabetically.", ""]
        for term in sorted(data):
            hits = data[term]
            lines.append(f"## {term} ({len(hits)} claims)")
            for h in hits:
                lines.append(f"- `{h['record']}` / `{h['claim']}`")
            lines.append("")
        if not data:
            lines.append("No entries: no matching term found in the records.")
        w(fname, lines)
    term_index("SYMPTOMS_A_Z.md", "Symptoms A-Z", idx["symptoms"])
    term_index("MEDICATIONS_A_Z.md", "Medicines A-Z", idx["medicines"])
    term_index("DIAGNOSTIC_TESTS.md", "Diagnostic tests", idx["tests"])
    term_index("TREATMENTS.md", "Treatments and self-care", idx["treatments"])
    term_index("EMERGENCY_WARNING_SIGNS.md", "Emergency and urgent-advice wording (numbers and words as they occur)", idx["emergency_signs"])
    term_index("POPULATIONS.md", "Population-specific guidance", idx["populations"])
    # terminology
    lines = header + ["# Terminology and synonyms", "", "Terms in parentheses in record titles (as the record writes them).", ""]
    for s in sorted(idx["synonyms"], key=lambda x: (x["term"].lower(), x["record"])):
        lines.append(f"- {s['term']} — `{s['record']}`")
    w("TERMINOLOGY_AND_SYNONYMS.md", lines)
    # cross references
    lines = header + ["# Cross-references between records", "", "Two records are listed as related when they cite at least one source in common.", ""]
    for x in idx["cross_references"]:
        if x.get("reason"):
            lines.append(f"- `{x['a']}` ↔ `{x['b']}` — {x['reason']}")
        else:
            lines.append(f"- `{x['a']}` ↔ `{x['b']}` — shared source ids: {', '.join(x['shared_sources'])}")
    w("CROSS_REFERENCES.md", lines)


def write_json(idx):
    out = {"records": idx["records"], "conditions_az": idx["conditions_az"],
           "folders": {k: v for k, v in sorted(idx["folders"].items())},
           "symptoms": idx["symptoms"], "medicines": idx["medicines"], "tests": idx["tests"],
           "treatments": idx["treatments"], "emergency_signs": idx["emergency_signs"],
           "populations": idx["populations"], "synonyms": idx["synonyms"],
           "cross_references": idx["cross_references"]}
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")


if __name__ == "__main__":
    idx = build()
    write_md(idx)
    write_json(idx)
    print("records", len(idx["records"]), "conditions", len(idx["conditions_az"]), "folders", len(idx["folders"]),
          "symptom terms", len(idx["symptoms"]), "medicine terms", len(idx["medicines"]),
          "test terms", len(idx["tests"]), "treatment terms", len(idx["treatments"]),
          "emergency terms", len(idx["emergency_signs"]), "population groups", len(idx["populations"]),
          "synonyms", len(idx["synonyms"]), "cross-references", len(idx["cross_references"]))
