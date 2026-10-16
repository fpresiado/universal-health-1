# Infant Stool Color Reference

> **Classification Authority:** Narkewicz MR et al., Pediatrics 2019 (biliary atresia); AAP stool color card; see sources
> **Specialty:** Pediatric Gastroenterology / Hepatology

> **Provenance:** Exported from the GuardianNest app data files (`src/constants`) on 2026-10-16. Sources are those declared in the app file; they have **not** been independently re-verified against the primary source by a clinician. The HSV/hex values used by the app for image classification are app-specific approximations and are deliberately omitted here. Treat as patient-education grade until clinician-reviewed. Not medical advice.

| Color | Status | Biliary atresia warning | Clinical description |
|---|---|---|---|
| White / Pale Clay / Acholic | emergency | Yes | Pale, clay, or chalky white stool (acholic) indicates absence of bile pigment. In infants and young children this is a RED FLAG for biliary atresia or other cholestatic liver disease. Biliary atresia requires surgery (Kasai procedure) before 60–90 days of life for best outcomes. Any persistently pale stool in a jaundiced newborn or infant MUST be evaluated by a physician urgently. |
| Bright Red (Blood) | emergency | No | Bright red stool may indicate fresh lower GI bleeding — sources include anal fissure (most common in infants), intussusception, Meckel's diverticulum, infectious colitis, or milk protein allergy with colitis. In a well infant with small streaks of blood: mention to pediatrician. In an ill infant (pain, vomiting, lethargy) with bloody stool: EMERGENCY — call 911 or go to ER immediately. |
| Black / Tarry (Melena) | emergency | No | Tarry black stool (melena) indicates digested blood from upper GI tract (stomach, small intestine). Causes include swallowed maternal blood (newborn), peptic ulcer, esophageal varices, or Meckel's diverticulum. Exception: iron supplements and some foods (black beans, prunes) can darken stool. If not explained by diet/iron, seek emergency care. Also note: meconium (first 1–3 days of life) is normally dark/black. |
| Yellow / Seedy / Mustard | normal | No | Normal for exclusively breastfed infants. Breastfed stool is typically soft, seedy, or watery and ranges from pale yellow to bright yellow-orange. Frequency varies widely — daily to once every 7–10 days in a thriving, settled breastfed infant is normal. Color comes from urobilin, a bile breakdown product. |
| Tan / Pasty / Light Brown | normal | No | Normal for formula-fed infants. Typically firmer, pastier, and more uniformly shaped than breastfed stool. Color ranges from tan to medium brown. 1–2 times per day is typical, though variation is normal. Mild yellowing to brownish hues after solids introduction is expected. |
| Green (Diet-Related) | normal | No | Green stool is common and usually benign. Causes include: rapid intestinal transit (stool moves too fast for bile to fully oxidize to brown), spinach/peas/other green vegetables, iron-fortified formula, or foremilk/hindmilk imbalance in breastfeeding. Concerning if accompanied by frothiness, mucus, and frequent loose stools — may indicate oversupply or intolerance. |
| Brown (Medium to Dark) | normal | No | Standard stool color for children on solid diets. Brown color results from stercobilin, a breakdown product of bilirubin. Ranges from light brown to dark chocolate brown. Darker shades may follow meat consumption, while lighter shades after dairy-heavy meals. Any shade of brown without other symptoms is normal. |

## Source attribution (verbatim from the data file's header comment)

```text
GuardianNest — Stool Color Reference with HSV Ranges for VisionAI Classification

Sources:
  - Narkewicz MR, et al. "Biliary atresia: an American perspective."
    Pediatrics. 2019;144(6):e20190915. (Pale/acholic stool as BA warning)
  - Pediatric GI Society stool color card (Johnson & Johnson, distributed via AAP).
  - Liacouras CA, et al. "Eosinophilic esophagitis." J Allergy Clin Immunol. 2011.
  - Treem WR. "Gastrointestinal bleeding in children." Gastrointest Endoscopy Clin N Am.
    1994;4(1):75-97.
  - Biliary Atresia Research Consortium (BARC). baresearch.org.
  - HSV color ranges approximated from clinical stool color photography studies and
    are intended as initial classification hints only — NOT for final diagnosis.
    TODO: Refine HSV ranges using calibrated stool photography dataset.

IMPORTANT: This tool is a PARENT EDUCATION feature only.
  - "concerning" or "emergency" output MUST trigger physician referral message.
  - NEVER use for diagnostic conclusions.
  - Biliary atresia is a medical emergency — untreated, leads to liver failure by age 2.
```
