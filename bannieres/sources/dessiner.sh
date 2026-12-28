#!/usr/bin/env bash
# Redessine toutes les bannières dans le dossier parent, ou seulement celles données : ./dessiner.sh 06 11
set -euo pipefail
cd "$(dirname "$0")"
[ -d node_modules ] || npm install --no-package-lock --silent
TRADUITES="01 02 05 08 11"
for n in ${@:-01 02 03 04 05 06 07 08 09 10 11 12}; do
  # le dessin d'une bannière est le script qui porte son nom ; les autres préparent ses données
  s=$(ls ../"$n"-*.svg | head -1 | sed -E 's|.*/([0-9]{2})-([a-z0-9-]+)\..*|\1_\2.py|')
  python3 "$s" > /dev/null
  case " $TRADUITES " in *" $n "*) LANGUE=en python3 "$s" > /dev/null ;; esac
  echo "$n : ${s%.py}"
done
