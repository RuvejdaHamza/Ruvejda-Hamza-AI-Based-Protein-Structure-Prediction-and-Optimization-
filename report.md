# Raport i shkurtër: rezultatet më të mira të modelit HP

## Përmbledhje

Modeli HP në rrjetë është një abstraksion algoritmik i thjeshtuar. Ai nuk parashikon struktura proteinash të verifikuara eksperimentalisht. Energjia më e ulët (më negative) tregon më shumë kontakte H-H jo të njëpasnjëshme sipas modelit.

## Rezultatet kryesore 2D

Arkivi 2D përmban 1,200 ekzekutime të përfunduara: 40 raste, 10 përsëritje dhe buxhet 200 vlerësimesh. GA dha energjinë mesatare më të mirë në këtë grup, `-4.210`; hibridi arriti `-4.065`, ndërsa SA `-3.073`.

| Gjatësia | Algoritmi me energjinë mesatare më të mirë | Energjia mesatare |
|---:|---|---:|
| 8 | GA | -1.63 |
| 12 | GA | -2.90 |
| 16 | GA | -4.16 |
| 20 | GA | -5.01 |
| 30 | GA | -7.35 |

Këto janë mesatare nga grupi historik i testeve, jo garanci për sekuenca të tjera.

![Energjia 2D sipas gjatësisë](results/analysis/plots/final_energy_vs_length.png)

## Shkallëzimi 2D deri në 100

Seria 2D përfshin 396 ekzekutime me nga 20 vlerësime të lejuara dhe tri përsëritje për çdo çift rast–algoritëm. Të gjitha strukturat më të mira ishin të vlefshme. Për N=8–30 u përdorën tri sekuenca sintetike dhe katër fragmente proteinash për gjatësi. Për N=50, 75 dhe 100 u përdorën tri sekuenca sintetike për gjatësi. Arkivi 2D dhe studimi 3D përdorin buxhet 200, ndaj vlerat e energjisë nga kjo seri nuk japin një krahasim me buxhet të barabartë me ato studime.

| Masa më e mirë në serinë 2D deri në 100 | Rezultati | Algoritmi |
|---|---:|---|
| Rezultati më i ulët në një ekzekutim | **−37** | GA |

GA e arriti energjinë −37 në përsëritjen e dytë të rastit `2d_synthetic_H70_block_N100`, me 20 vlerësime dhe strukturë përfundimtare të vlefshme.

Tabela tregon mesataren e energjisë më të mirë sipas gjatësisë. Vlera më negative tregon më shumë kontakte H–H.

| N | Ekzekutime | GA | SA | GA + SA |
|---:|---:|---:|---:|---:|
| 8 | 63 | -1.381 | -1.000 | -1.524 |
| 12 | 63 | -2.524 | -1.810 | -2.238 |
| 16 | 63 | -3.476 | -2.429 | -3.429 |
| 20 | 63 | -4.333 | -3.048 | -4.476 |
| 30 | 63 | -6.476 | -3.762 | -5.571 |
| 50 | 27 | -7.667 | -4.333 | -8.222 |
| 75 | 27 | -11.556 | -6.556 | -11.222 |
| 100 | 27 | -16.000 | -12.889 | -16.333 |

Për tri gjatësitë më të mëdha, mesataret për çdo rast sintetik janë:

| N | Rasti sintetik | GA | SA | GA + SA |
|---:|---|---:|---:|---:|
| 50 | Bllok me 70% H | -17.000 | -8.000 | -18.333 |
| 50 | Bllok me 70% P | -6.000 | -5.000 | -6.333 |
| 50 | H/P të alternuara | 0.000 | 0.000 | 0.000 |
| 75 | Bllok me 70% H | -25.000 | -11.667 | -24.000 |
| 75 | Bllok me 70% P | -9.667 | -8.000 | -9.667 |
| 75 | H/P të alternuara | 0.000 | 0.000 | 0.000 |
| 100 | Bllok me 70% H | -34.333 | -27.333 | -34.000 |
| 100 | Bllok me 70% P | -13.667 | -11.333 | -15.000 |
| 100 | H/P të alternuara | 0.000 | 0.000 | 0.000 |

Matjet për N=100 përmbledhin nga nëntë ekzekutime për algoritëm.

| Algoritmi | Mediana e kohës (s) | Mediana e pikut të memories (B) | Mediana e strukturave unike të vlerësuara |
|---|---:|---:|---:|
| GA | 0.044 | 104401 | 20 |
| SA | 3.542 | 528537 | 20 |
| GA + SA | 0.036 | 104913 | 20 |

Të dhënat bruto, përmbledhjet dhe konvergjenca ruhen te `results/scalability/2d_through_100/`.

![Energjia 2D sipas gjatësisë me buxhet 20](results/scalability/2d_through_100/plots/energy_vs_length.png)

![Koha 2D sipas gjatësisë me buxhet 20](results/scalability/2d_through_100/plots/runtime_vs_length.png)

![Memoria 2D sipas gjatësisë me buxhet 20](results/scalability/2d_through_100/plots/memory_vs_length.png)

![Konvergjenca e algoritmeve 2D me buxhet 20](results/scalability/2d_through_100/plots/convergence_2d.png)

## Rezultatet kryesore 3D

Studimi 3D përfundoi 1,320 ekzekutime me buxhet 200 dhe 10 përsëritje për çdo rast/algoritëm. U mbuluan të gjitha gjatësitë 8, 12, 16, 20, 30, 50, 75 dhe 100; të gjitha strukturat përfundimtare ishin të vlefshme.

| Masa më e mirë në këtë grup | Rezultati | Algoritmi |
|---|---:|---|
| Energjia mesatare më e ulët | -7.064 | Hibrid GA + SA |
| Energjia mesatare e normalizuar më e ulët për mbetje | -0.2691 | GA |
| Rezultati më i ulët në një ekzekutim | -51 | Hibrid GA + SA |
| Norma më e lartë e kandidatëve të vlefshëm | 70.07% | SA |
| Mediana më e ulët e kohës | 0.0223 s | GA |
| Mediana më e ulët e memories së gjurmuar | 5,949 B | SA |

Energjia mesatare e GA-së ishte pothuajse e njëjtë (`-7.039`), dhe mediana e energjisë ishte `-5` për të tre algoritmet. Devijimet standarde ishin të mëdha (8.1–8.8), ndaj rezultatet nuk tregojnë një fitues të përgjithshëm. Një matje e kohës së hibridit arriti 3,666.58 s; për këtë arsye raportohen medianat dhe maksimumet, jo vetëm mesataret.

![Energjia 3D sipas gjatësisë](results/scalability/full_3d/plots/energy_vs_length.png)

![Koha 3D sipas gjatësisë](results/scalability/full_3d/plots/runtime_vs_length.png)

![Memoria 3D sipas gjatësisë](results/scalability/full_3d/plots/memory_vs_length.png)

## Krahasimi 2D dhe 3D me të njëjtin buxhet

U testuan 44 raste të përbashkëta me gjatësi 8, 12, 16, 20, 30, 50, 75 dhe 100. Për çdo sekuencë dhe algoritëm u bënë tri përsëritje në secilin dimension, me kufi 40 vlerësime. Çiftet përdorin të njëjtën farë bazë për përsëritje dhe secili optimizues nxjerr farën e vet nga identifikuesi i rastit. Të 792 strukturat më të mira ishin të vlefshme.

Nga 396 çiftet, 3D arriti energji më të ulët në **132**, 2D në **83** dhe **181** dolën barazim. Tabela jep përmbledhjen mbi të njëjtën përzierje rastesh për çdo algoritëm e dimension.

| Dim. | Algoritmi | Energjia mes. | Minimumi | Koha mediane (s) | Memoria mediane (B) |
|---:|---|---:|---:|---:|---:|
| 2D | GA | -5.424 | -37 | 0.0072 | 16173 |
| 2D | GA + SA | -5.394 | -36 | 0.0074 | 14995 |
| 2D | SA | -3.811 | -32 | 0.2496 | 18797 |
| 3D | GA | -5.742 | -42 | 0.0081 | 10053 |
| 3D | GA + SA | -5.871 | -41 | 0.0083 | 8869 |
| 3D | SA | -4.106 | -40 | 0.0084 | 6293 |

Minimumet e vëzhguara me buxhet 40 dolën në këto raste.

- Në **2D**, energjia minimale ishte **-37** me GA, N=100, rasti `2d_synthetic_H70_block_N100`, përsëritja 2.
- Në **3D**, energjia minimale ishte **-42** me GA, N=100, rasti `3d_synthetic_H70_block_N100`, përsëritja 3.

Për kohën dhe memorien u matën implementimet e përdorura në projekt. Dallimet në lëvizje, gjenerim kandidatësh dhe mënyrën e mbajtjes së historikut ndikojnë në këto matje krahas dimensionit të rrjetës.

Në 3D regjistrohet energjia më e mirë e arritur pas çdo vlerësimi. Në 2D, GA dhe hibridi regjistrojnë energjinë në pika të caktuara, si pas inicializimit të popullatës. Grafiku mban vlerën e fundit të regjistruar midis pikave dhe pas ndalimit të hershëm. Çdo vijë nis kur të gjitha ekzekutimet e grupit kanë vlerë; segmentet para pikës së parë të 2D GA dhe hibridit nuk krahasohen.

CSV-ja `paired_comparison.csv` ruan çiftet individuale. Seritë e konvergjencës ruhen në `convergence_runs.csv` dhe `convergence_summary.csv`.

![Konvergjenca mesatare 2D dhe 3D me buxhet 40](results/scalability/matched_2d_3d/plots/convergence_2d_3d.png)

![Energjia 2D dhe 3D sipas gjatësisë me buxhet 40](results/scalability/matched_2d_3d/plots/energy_vs_length.png)

![Koha 2D dhe 3D sipas gjatësisë me buxhet 40](results/scalability/matched_2d_3d/plots/runtime_vs_length.png)

![Memoria 2D dhe 3D sipas gjatësisë me buxhet 40](results/scalability/matched_2d_3d/plots/memory_vs_length.png)

## Reduktimi i hapësirës së kërkimit

Në 2D, filtrimi përdor kontrollin e përplasjeve dhe identifikimin e konfigurimeve të përsëritura. Në 3D, përplasjet refuzohen dhe energjia llogaritet vetëm një herë për çdo klasë simetrie të rrjetës kubike. Çelësi kodon hapat e zinxhirit sipas rendit dhe orientimit të parë të boshteve. Zhvendosjet, rrotullimet dhe pasqyrimet ruajnë kontaktet H–H dhe përdorin të njëjtën energji. Ndërtimi i çelësit kushton O(N), ndërsa ruajtja e çelësave kërkon deri në O(BN) memorie shtesë për buxhet B.

Prova 3D përsëriti 396 ekzekutimet e krahasimit me buxhet 40. Nga 15,840 kërkesa për energji, **1,592 (10.05%)** u shërbyen nga cache-i. Nga 22,124 kandidatë të gjeneruar, 6,284 u refuzuan për përplasje. Bashkë me dublikatat, **7,876 kandidatë (35.60%)** u trajtuan pa një llogaritje të re të energjisë. Përqindja mat kandidatët e gjeneruar gjatë provës. Madhësia e hapësirës teorike mbetet një kufi i sipërm eksponencial.

| Algoritmi | Kandidatë të gjeneruar | Përplasje | Kërkesa nga cache-i | Llogaritje unike | Pa llogaritje të re |
|---|---:|---:|---:|---:|---:|
| GA | 8,274 | 2,994 | 597 | 4,683 | 43.40% |
| GA + SA | 6,479 | 1,199 | 433 | 4,847 | 25.19% |
| SA | 7,371 | 2,091 | 562 | 4,718 | 35.99% |
| Gjithsej | 22,124 | 6,284 | 1,592 | 14,248 | 35.60% |

Buxheti numëron edhe kërkesat e shërbyera nga cache-i. Me të njëjtat fara, energjitë më të mira dhe historiku i konvergjencës përputhen me provën e mëparshme në të 396 ekzekutimet. Memoria e gjurmuar u rrit në medianë për secilin algoritëm, pasi tani mbahen çelësat e konfigurimeve të vlerësuara.

![Pjesa e kandidatëve 3D të refuzuar ose të shërbyer nga cache-i sipas gjatësisë](results/scalability/reduction_3d/plots/eliminated_fraction_vs_length.png)

## Rezultate të pjesshme dhe kufizime

- Piloti përdori buxhet 20 dhe një përsëritje. Për SA në 2D, mediana e kohës ishte 8.899 s në N=200. Kjo nuk është provë e plotë për atë gjatësi.
- Prova 2D me buxhet 200 u ndërpre pas gjashtë ekzekutimeve për një sekuencë N=50. Koha e tyre e mbledhur ishte 627.39 s dhe një ekzekutim i SA zgjati 333.65 s.
- Studimi historik 3D me buxhet 200 nuk regjistroi konvergjencën. Prova e çiftuar me buxhet 40 e mat atë për të dy dimensionet. Në CSV-të historike 3D, numri i eksplorimeve numëronte kërkesat e vlerësimit. Në CSV-të e provës së reduktimit, ai numëron klasat e simetrisë me energji të llogaritur.
- Norma e kandidatëve të pavlefshëm llogaritet kundrejt kandidatëve të gjeneruar, jo kundrejt gjithë hapësirës teorike.
- Kujtesa matet me `tracemalloc`; nuk është memoria totale e procesit.

Të dhënat bruto dhe përmbledhjet janë te `results/scalability/full_3d/`. Statusi dhe CSV-ja e pjesshme 2D janë te `results/scalability/full_2d_50_100/`. Metodologjia, kompleksiteti dhe përshkrimi i plotë i projektit ruhen te `README.md`.

## Riprodhimi dhe testet

```powershell
py -3.14 -m scripts.scalability_experiments --dimension 3 --lengths 8,12,16,20,30,50,75,100 --budget 40 --replicates 3 --output-dir results/scalability/reduction_3d
py -3.14 -m scripts.scalability_experiments --dimension both --lengths 8,12,16,20,30,50,75,100 --budget 40 --replicates 3 --output-dir results/scalability/matched_2d_3d
py -3.14 -m scripts.scalability_experiments --dimension 2 --lengths 8,12,16,20,30,50,75,100 --budget 20 --replicates 3 --output-dir results/scalability/2d_through_100
py -3.14 -m scripts.scalability_experiments --dimension 3 --budget 200 --replicates 10 --output-dir results/scalability/full_3d
$env:PYTHONPATH = "src"
py -3.14 -m unittest discover -s tests -v
```

Të 135 testet kaluan me Python 3.14.


## Përfaqësimi dhe funksioni i energjisë

Sekuenca e aminoacideve kthehet në etiketa hidrofobike/polare (`H`/`P`) dhe pozicionohet në rrjetë 2D ose 3D. Për strukturë të vlefshme, `E(S) = -epsilon * C_HH(S)`, ku `C_HH` numëron kontaktet H-H që nuk janë të njëpasnjëshme në sekuencë. Përplasjet refuzohen si kufizim i fortë. GA dhe hibridi përdorin mutacion/kryqëzim; SA përdor lëvizje lokale dhe struktura e pavlefshme nuk merr energji.

## Përputhja me kërkesat e projektit

| Kërkesa | Zgjidhja në projekt | Statusi |
|---|---|---|
| Përfaqësimi i proteinës në 2D/3D | Sekuencat HP vendosen në rrjetë katrore ose kubike; lidhshmëria dhe vetëshmangia verifikohen. | Zbatuar |
| Strukturat e të dhënave | Koordinatat zëna kontrollohen me hash set/map; strukturat ruhen si lista/tuple koordinatash ose si gjenome drejtimesh. | Zbatuar |
| Funksioni energjetik | Energjia shpërblen kontaktet H-H jo të njëpasnjëshme; përplasjet refuzohen si struktura të pavlefshme. | Zbatuar dhe testuar |
| Të paktën dy algoritme kërkimi | GA dhe SA; gjithashtu hibridi GA + SA. | Zbatuar |
| Reduktimi i hapësirës | Kontroll i përplasjeve dhe identifikim i dublikatave në 2D. Në 3D, përplasjet refuzohen dhe energjia ripërdoret për konfigurime simetrike. | Zbatuar dhe matur në 2D dhe 3D |
| Përmirësimi lokal | Mutacione/kryqëzim GA, lëvizje lokale SA dhe rafinim hibrid; zinxhiri i vlefshëm ruhet. | Zbatuar |
| Parametra hyrës dhe kufizime | CLI/web pranojnë sekuencë ose gjatësi, seed, buxhet; CLI 2D mbështet parametra energjie dhe kufizime strukturore. | Zbatuar |
| Dalje dhe krahasim | Strukturë, energji, vlefshmëri, numra kandidatësh, kohë, memorie, grafikë dhe konvergjencë 2D e 3D. | Zbatuar |
| Eksperimente dhe shkallëzim | Krahasim i çiftuar 2D dhe 3D deri në 100 me tri përsëritje dhe buxhet 40. | Zbatuar deri në N=100 |
| Kompleksiteti teorik kundrejt matjeve | Analiza Big O dhe diskutimi i kufizimeve praktike gjenden në README. Rezultatet tregojnë koston e kandidatëve lokalë dhe vlera të larta të kohës së murit. | Përshkruar |
| Krahasimi i hibridit | Hibridi matet me të njëjtin buxhet; nuk supozohet se fiton. Në 3D energjia mesatare ishte afër GA-së. | Zbatuar |
| Kufiri shkencor i modelit | HP në rrjetë është abstraksion; nuk është parashikim biologjik i validuar. | Deklaruar |

## Kompleksiteti në kohë dhe memorie

Le të jetë `N` gjatësia, `B` buxheti i vlerësimeve dhe `P` madhësia e popullatës. Vlerësimet më poshtë janë kufij konservatorë për kandidatët dhe mekanizmat aktualë të provave; nuk janë kohë të matura.

| Pjesa | Koha | Memoria shtesë | Shënim |
|---|---:|---:|---|
| Llogaritja e energjisë | O(N) | O(N) | Ndërton/kontrollon fqinjësinë për kontaktet. |
| Zbulimi i përplasjeve | O(N) | O(N) | Hash set/map për koordinatat e zëna. |
| Mutacioni i gjenomit | O(N) | O(N) | Kalon përgjatë hapave të zinxhirit. |
| SA | O(B^2 N) worst-case; zakonisht afër O(BN) | O(BN) | Kufiri i tentativave për lëvizje dhe gjendjet e eksploruara mund ta rrisin koston. |
| GA | O(B^2 N) worst-case | O(PN + BN) | Riprovimet e pasardhësve kufizohen; popullata dhe çelësat e eksplorimit ruhen. |
| GA + SA | O(B^2 N) worst-case | O(PN + BN) | Ndan të njëjtin buxhet evaluimesh, por përfshin të dy mekanizmat. |

Kufiri i sipërm teorik për ecjet vetëshmangëse rritet eksponencialisht: `4 * 3^(N-2)` në 2D dhe `6 * 5^(N-2)` në 3D për N >= 2. Prandaj algoritmet shqyrtojnë vetëm një pjesë të konfigurimeve. Norma e refuzimeve llogaritet kundrejt kandidatëve të gjeneruar; ajo nuk është përqindje e hapësirës së plotë të eliminuar.

<!-- sequence comparison tables -->

## Krahasimi i sekuencave të arkivit 2D

Energjia është mesatarja e energjisë më të mirë në 10 përsëritje për algoritëm; numri më negativ në çdo rresht shënohet me **bold**. Kjo tabelë përfshin 40 rastet e arkivit 2D me buxhet 200.

| N | Sekuenca / rasti | GA | SA | GA + SA |
|---:|---|---:|---:|---:|
| 8 | `real_CYCS_N8` | **-2.000** | -1.700 | **-2.000** |
| 8 | `real_HBB_N8` | **-2.000** | -1.900 | -1.900 |
| 8 | `real_INS_N8` | **-3.000** | -2.900 | **-3.000** |
| 8 | `real_LYZ_N8` | **-3.000** | **-3.000** | **-3.000** |
| 8 | `syn_H70_N8` | **-2.000** | **-2.000** | **-2.000** |
| 8 | `syn_P70_N8` | **0.000** | **0.000** | **0.000** |
| 8 | `syn_alternating_N8` | **0.000** | **0.000** | **0.000** |
| 8 | `syn_balanced_blocks_N8` | **-1.000** | **-1.000** | **-1.000** |
| 12 | `real_CYCS_N12` | **-3.700** | -2.900 | -3.000 |
| 12 | `real_HBB_N12` | **-3.600** | -2.100 | -2.600 |
| 12 | `real_INS_N12` | -5.100 | -3.800 | **-5.300** |
| 12 | `real_LYZ_N12` | **-5.200** | -4.600 | -5.100 |
| 12 | `syn_H70_N12` | **-3.600** | -3.100 | -3.300 |
| 12 | `syn_P70_N12` | **0.000** | **0.000** | **0.000** |
| 12 | `syn_alternating_N12` | **0.000** | **0.000** | **0.000** |
| 12 | `syn_balanced_blocks_N12` | **-2.000** | **-2.000** | **-2.000** |
| 16 | `real_CYCS_N16` | **-5.200** | -2.800 | -4.900 |
| 16 | `real_HBB_N16` | **-4.200** | -3.000 | -4.000 |
| 16 | `real_INS_N16` | -7.500 | -5.600 | **-7.800** |
| 16 | `real_LYZ_N16` | **-7.000** | -5.600 | -6.600 |
| 16 | `syn_H70_N16` | -5.400 | -4.400 | **-5.600** |
| 16 | `syn_P70_N16` | **-1.000** | **-1.000** | **-1.000** |
| 16 | `syn_alternating_N16` | **0.000** | **0.000** | **0.000** |
| 16 | `syn_balanced_blocks_N16` | **-3.000** | -2.700 | **-3.000** |
| 20 | `real_CYCS_N20` | **-5.100** | -3.100 | -4.800 |
| 20 | `real_HBB_N20` | **-5.700** | -3.900 | -5.300 |
| 20 | `real_INS_N20` | **-9.000** | -6.500 | -8.900 |
| 20 | `real_LYZ_N20` | **-7.800** | -4.300 | -7.400 |
| 20 | `syn_H70_N20` | **-6.500** | -4.200 | **-6.500** |
| 20 | `syn_P70_N20` | **-2.000** | -1.800 | **-2.000** |
| 20 | `syn_alternating_N20` | **0.000** | **0.000** | **0.000** |
| 20 | `syn_balanced_blocks_N20` | **-4.000** | -2.900 | **-4.000** |
| 30 | `real_CYCS_N30` | **-6.200** | -4.500 | -6.100 |
| 30 | `real_HBB_N30` | **-8.700** | -5.500 | -7.200 |
| 30 | `real_INS_N30` | **-13.300** | -8.700 | -12.600 |
| 30 | `real_LYZ_N30` | -9.600 | -6.700 | **-9.900** |
| 30 | `syn_H70_N30` | -10.500 | -8.000 | **-10.700** |
| 30 | `syn_P70_N30` | -3.500 | -2.600 | **-3.600** |
| 30 | `syn_alternating_N30` | **0.000** | **0.000** | **0.000** |
| 30 | `syn_balanced_blocks_N30` | **-7.000** | -4.100 | -6.500 |

## Krahasimi i të gjitha sekuencave 3D

Energjia është mesatarja e energjisë më të mirë në 10 përsëritje për algoritëm; numri më negativ në çdo rresht shënohet me **bold**. Këto tabela përfshijnë të gjitha rastet e plota të dimensionit 3D.

| N | Sekuenca / rasti | GA | SA | GA + SA |
|---:|---|---:|---:|---:|
| 8 | `3d_real_CYCS_P99999_N8` | **-2.000** | -1.900 | **-2.000** |
| 8 | `3d_real_HBB_P68871_N8` | -1.900 | -1.900 | **-2.000** |
| 8 | `3d_real_INS_P01308_N8` | **-3.700** | -3.600 | -3.400 |
| 8 | `3d_real_LYZ_P61626_N8` | **-3.700** | -3.200 | -3.600 |
| 8 | `3d_synthetic_H70_block_N8` | **-2.000** | -1.900 | **-2.000** |
| 8 | `3d_synthetic_P70_block_N8` | **0.000** | **0.000** | **0.000** |
| 8 | `3d_synthetic_alternating_N8` | **0.000** | **0.000** | **0.000** |
| 12 | `3d_real_CYCS_P99999_N12` | **-4.200** | -4.000 | -3.800 |
| 12 | `3d_real_HBB_P68871_N12` | **-3.300** | -2.700 | **-3.300** |
| 12 | `3d_real_INS_P01308_N12` | **-6.200** | -5.900 | -5.800 |
| 12 | `3d_real_LYZ_P61626_N12` | **-6.600** | -6.500 | -6.500 |
| 12 | `3d_synthetic_H70_block_N12` | **-4.600** | -4.400 | -4.200 |
| 12 | `3d_synthetic_P70_block_N12` | **0.000** | **0.000** | **0.000** |
| 12 | `3d_synthetic_alternating_N12` | **0.000** | **0.000** | **0.000** |
| 16 | `3d_real_CYCS_P99999_N16` | **-5.100** | -4.400 | -4.500 |
| 16 | `3d_real_HBB_P68871_N16` | -4.600 | -3.700 | **-4.900** |
| 16 | `3d_real_INS_P01308_N16` | **-9.400** | -8.800 | -9.100 |
| 16 | `3d_real_LYZ_P61626_N16` | **-8.300** | **-8.300** | -8.000 |
| 16 | `3d_synthetic_H70_block_N16` | -6.900 | -6.200 | **-7.500** |
| 16 | `3d_synthetic_P70_block_N16` | **-1.000** | -0.900 | **-1.000** |
| 16 | `3d_synthetic_alternating_N16` | **0.000** | **0.000** | **0.000** |
| 20 | `3d_real_CYCS_P99999_N20` | **-5.900** | -5.300 | -5.500 |
| 20 | `3d_real_HBB_P68871_N20` | **-6.500** | -5.600 | -5.800 |
| 20 | `3d_real_INS_P01308_N20` | -10.900 | **-11.200** | -10.700 |
| 20 | `3d_real_LYZ_P61626_N20` | -8.200 | **-8.900** | **-8.900** |
| 20 | `3d_synthetic_H70_block_N20` | **-8.600** | -8.300 | -8.300 |
| 20 | `3d_synthetic_P70_block_N20` | **-2.000** | -1.800 | **-2.000** |
| 20 | `3d_synthetic_alternating_N20` | **0.000** | **0.000** | **0.000** |
| 30 | `3d_real_CYCS_P99999_N30` | **-7.400** | -5.900 | -6.500 |
| 30 | `3d_real_HBB_P68871_N30` | -8.700 | **-9.100** | -9.000 |
| 30 | `3d_real_INS_P01308_N30` | -16.000 | **-16.400** | -16.300 |
| 30 | `3d_real_LYZ_P61626_N30` | **-10.900** | -10.600 | -10.600 |
| 30 | `3d_synthetic_H70_block_N30` | **-13.000** | -12.700 | **-13.000** |
| 30 | `3d_synthetic_P70_block_N30` | **-4.000** | **-4.000** | -3.700 |
| 30 | `3d_synthetic_alternating_N30` | **0.000** | **0.000** | **0.000** |
| 50 | `3d_synthetic_H70_block_N50` | -22.100 | -19.500 | **-24.100** |
| 50 | `3d_synthetic_P70_block_N50` | -7.900 | -7.100 | **-8.200** |
| 50 | `3d_synthetic_alternating_N50` | **0.000** | **0.000** | **0.000** |
| 75 | `3d_synthetic_H70_block_N75` | -32.400 | -31.600 | **-34.000** |
| 75 | `3d_synthetic_P70_block_N75` | -12.400 | -11.800 | **-12.500** |
| 75 | `3d_synthetic_alternating_N75` | **0.000** | **0.000** | **0.000** |
| 100 | `3d_synthetic_H70_block_N100` | -42.600 | -38.900 | **-43.100** |
| 100 | `3d_synthetic_P70_block_N100` | -16.700 | -16.800 | **-17.000** |
| 100 | `3d_synthetic_alternating_N100` | **0.000** | **0.000** | **0.000** |
