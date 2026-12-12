# Simpsona paradokss Latvijas augstākās izglītības dzimumu statistikā

Programma aprēķina sieviešu īpatsvaru absolventu vidū (kopā un katrā izglītības tematiskajā grupā), veic Kitagavas dekompozīciju un pārbauda Simpsona paradoksu, salīdzinot 2015. un 2025. gadu.

## Dati

Centrālā statistikas pārvalde. (2026). Augstskolās un koledžās uzņemtie un grādu ieguvušie pēc dzimuma, izglītības tematiskās grupas, iestādes juridiskā statusa un izglītības līmeņa 1997–2025 (IGA040) [Datu tabula]. Oficiālās statistikas portāls. Skatīts 2026. gada 12. septembrī, no https://data.stat.gov.lv/pxweb/lv/OSP_PUB/START__IZG__AI__IGA/IGA040/

Datu fails: `Tabula ar datiem.xlsx`.

## Palaišana

1. Uzstādīt [uv](https://docs.astral.sh/uv/).
2. Projekta mapē palaist:

   ```
   uv run simpsona-paradokss-lv
   ```

## Rezultāti

Programma izveido mapi `Rezultati`.

Grafiki:

- `grafiks_P.png` – sieviešu īpatsvars visu absolventu vidū 2015–2025
- `grafiks_p_g.png` – sieviešu īpatsvars katrā tematiskajā grupā 2015–2025
- `grafiks_w_g.png` – tematisko grupu īpatsvars absolventu skaitā 2015–2025
- `grafiks_E_I_E_S.png` – grupu ieguldījums iekšgrupu un struktūras efektā (2015 pret 2025)

Tabulas:

- `tabula_grupas.xlsx` – rādītāji pa grupām (p_g, w_g, to izmaiņas, E_I_g, E_S_g)
- `tabula_kopa.xlsx` – kopējie rādītāji (P, ΔP, E_I, E_S)

## Autors

Mykhailo, Rīgas 13. vidusskola, ZPD, 2026
