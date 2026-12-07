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

## Rezultate të pjesshme dhe kufizime

- Piloti përdori buxhet 20 dhe një përsëritje. Për SA në 2D, mediana e kohës ishte 8.899 s në N=200. Kjo nuk është provë e plotë për atë gjatësi.
- Prova 2D me buxhet 200 u ndërpre pas gjashtë ekzekutimeve për një sekuencë N=50. Koha e tyre e mbledhur ishte 627.39 s; një SA zgjati 333.65 s. Nuk ka rezultate të plota të reja 2D për N=50, 75, 100, 150 ose 200.
- Në 3D, optimizuesi nuk regjistron konvergjencën ose eliminimin e dublikatave. Numri i eksplorimeve në CSV përfaqëson thirrje vlerësimi dhe mund të përfshijë gjendje të përsëritura.
- Norma e kandidatëve të pavlefshëm llogaritet kundrejt kandidatëve të gjeneruar, jo kundrejt gjithë hapësirës teorike.
- Kujtesa matet me `tracemalloc`; nuk është memoria totale e procesit.

Të dhënat bruto dhe përmbledhjet janë te `results/scalability/full_3d/`. Statusi dhe CSV-ja e pjesshme 2D janë te `results/scalability/full_2d_50_100/`. Metodologjia, kompleksiteti dhe përshkrimi i plotë i projektit ruhen te `README.md`.

## Riprodhimi dhe testet

```powershell
py -3.14 -m scripts.scalability_experiments --dimension 3 --budget 200 --replicates 10 --output-dir results/scalability/full_3d
$env:PYTHONPATH = "src"
py -3.14 -m unittest discover -s tests -v
```

Testet e fundit: **133 kaluan**.
