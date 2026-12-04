#!/usr/bin/env bash
# setup_gdal_env.sh
# -----------------
# Helper for NATIVE Windows runs. It finds an existing GDAL + GEOS installation
# (e.g. OSGeo4W or QGIS) and exports the environment variables Django needs so
# `django.contrib.gis` can load the native libraries.
#
# USAGE (Git Bash, from the backend/ directory):
#   source setup_gdal_env.sh
#   python manage.py runserver
#
# If it prints "GDAL/GEOS not found", install OSGeo4W first:
#   1. Download the OSGeo4W Network Installer from https://osgeo.org/download/osgeo4w/
#   2. Run it -> "Advanced Install" -> install from the internet.
#   3. In the package list, select the "gdal" and "geos" packages (and accept
#      their dependencies), then finish the install (default path C:\OSGeo4W).
#   4. Re-run:  source setup_gdal_env.sh
#
# NOTE: Docker is the zero-GIS-install alternative (see docker-compose.yml).

set -u

gdal_dll=""
geos_dll=""
gdal_bin=""
gdal_data=""
proj_lib=""

search_roots=(
  "/c/OSGeo4W"
  "/c/OSGeo4W64"
  "/c/Program Files/GDAL"
  "/c/Program Files (x86)/GDAL"
  "/c/Program Files/QGIS 3.44.15"
  "/c/Program Files/QGIS 3.34.15"
)

for root in "${search_roots[@]}"; do
  [ -d "$root/bin" ] || continue
  if [ -z "$gdal_dll" ]; then
    g=$(ls "$root"/bin/gdal*.dll 2>/dev/null | head -n1 || true)
    if [ -n "$g" ]; then
      gdal_dll="$g"
      gdal_bin="$root/bin"
      [ -d "$root/share/gdal" ] && gdal_data="$root/share/gdal"
      [ -d "$root/share/proj" ] && proj_lib="$root/share/proj"
    fi
  fi
  if [ -z "$geos_dll" ]; then
    ge=$(ls "$root"/bin/geos_c*.dll 2>/dev/null | head -n1 || true)
    [ -n "$ge" ] && geos_dll="$ge"
  fi
done

if [ -z "$gdal_dll" ] || [ -z "$geos_dll" ]; then
  echo "GDAL/GEOS not found."
  echo "Install OSGeo4W (https://osgeo.org/download/osgeo4w/), select the 'gdal' and 'geos' packages,"
  echo "then run:  source setup_gdal_env.sh"
  return 0 2>/dev/null || exit 0
fi

to_win() { cygpath -w "$1" 2>/dev/null || echo "$1"; }

export GDAL_LIBRARY_PATH="$(to_win "$gdal_dll")"
export GEOS_LIBRARY_PATH="$(to_win "$geos_dll")"
[ -n "$gdal_data" ] && export GDAL_DATA="$(to_win "$gdal_data")"
[ -n "$proj_lib" ] && export PROJ_LIB="$(to_win "$proj_lib")"
export PATH="$gdal_bin:$PATH"

echo "GDAL_LIBRARY_PATH=$GDAL_LIBRARY_PATH"
echo "GEOS_LIBRARY_PATH=$GEOS_LIBRARY_PATH"
echo "GDAL_DATA=$GDAL_DATA"
echo "PROJ_LIB=$PROJ_LIB"
echo "Added to PATH: $gdal_bin"
echo "Now run:  python manage.py runserver"