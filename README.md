# Disaster Recovery System

Système d'auto-recovery qui détecte les pannes et redémarre 
les conteneurs automatiquement dès la détection.

Ce que ca fait :
- Health check toutes les 10s sur l'app Flask
- Détection automatique de panne
- Redémarrage du conteneur sans intervention manuelle
- Logging horodaté de chaque incident dans `incidents.log`

Stack :
Python · Docker · Docker Compose · Terraform · AWS EC2 · Linux

Lancer le projet
```bash
docker-compose up --build -d
python3 monitor.py
```

Log
```
2026-05-03 00:47:22 - Serveur DOWN
2026-05-03 00:47:23 - Auto-recovery déclenché
2026-05-03 00:47:33 - Serveur UP
```
