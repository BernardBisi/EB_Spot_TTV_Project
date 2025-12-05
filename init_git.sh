##!/bin/bash

#PROJECT_ROOT="EB_Spot_TTV_Project"

#cd $PROJECT_ROOT

#echo "Initializing git repository..."

#git init

## Create .gitignore
#cat << EOF > .gitignore
## Python
#__pycache__/
#*.pyc
#*.pyo
#*.pyd

## Jupyter
#.ipynb_checkpoints/

## Environments
#.env/
#.venv/
#env/
#venv/

## Data (we don't want raw or processed LC in repo)
#data_raw/
#data_processed/

## Logs
#logs/

## System
#.DS_Store
#Thumbs.db
#EOF

#git add .
#git commit -m "Initial commit: project structure"

#echo "Git repository initialized."

#!/bin/bash

echo "Initializing git repository..."

git init
git add .
git commit -m "Initial commit: project structure"

echo "Git repository initialized."


