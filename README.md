# clippy

`clippy` verarbeitet standardmäßig die Ausgabe von `git status --porcelain=v2`:

```powershell
git status --porcelain=v2 | clippy
```

Mit `--raw` kann stattdessen beliebiger Text von stdin ausgegeben werden:

```powershell
beispiel-befehl | clippy --raw
```

Im Raw-Modus behält `--path REGEX` nur passende Zeilen; `--ignore-case`
ignoriert dabei die Groß-/Kleinschreibung. `--save` kopiert den resultierenden
Text in die Zwischenablage. Ohne `--path` wird der gesamte Input kopiert.
Ohne `--raw` bleibt das Git-Status-Verhalten aktiv; `--output` gilt nur dafür.
