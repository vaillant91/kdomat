# 🦄 Surprise Secret Santa — Licorne magique 3D

Une petite expérience web en français : une licorne pastel en 3D, avec un bouton de réalité augmentée Android et une carte imprimable qui génère automatiquement son QR code.

## Pages

- `index.html` : la licorne 3D. Sur une tablette Android compatible, touche **« La faire apparaître dans ma chambre »** pour lancer la réalité augmentée.
- `carte.html` : la carte Secret Santa à imprimer. Son QR code renvoie automatiquement vers `index.html` sur le même site.
- `assets/licorne-magique.glb` : le modèle 3D de la licorne, versionné avec le site pour être disponible aussi bien avec une publication depuis la branche qu'avec GitHub Actions.

## Publication avec GitHub Pages

Le dépôt contient un workflow GitHub Actions (`.github/workflows/deploy-pages.yml`) pour publier automatiquement le site à chaque push sur `main`.

1. Dans GitHub, ouvre **Settings → Pages**.
2. Dans **Build and deployment**, sélectionne **GitHub Actions** comme source.
3. Le workflow `Deploy static site to GitHub Pages` publiera le site. Il se relance automatiquement lors des prochains commits sur `main`.
4. Une fois la publication terminée, ouvre `https://vaillant91.github.io/kdomat/carte.html`.
5. Imprime la carte avec le bouton prévu. Le QR code s'ouvrira directement vers `https://vaillant91.github.io/kdomat/index.html`.

## Utilisation sur Android

1. Scanne le QR code avec l'appareil photo ou Google Lens.
2. Ouvre le lien avec Chrome.
3. Appuie sur **« La faire apparaître dans ma chambre »**. Le site essaie d'abord WebXR dans Chrome, puis Scene Viewer si nécessaire.
4. Suis les instructions affichées pour placer la licorne dans la pièce.

La vue 3D fonctionne dans un navigateur moderne. La réalité augmentée native dépend de la compatibilité ARCore de la tablette Android ainsi que des services Google Play pour la réalité augmentée. Si l'AR n'est pas prise en charge, le modèle reste visible et manipulable en 3D.

Une connexion Internet est nécessaire au chargement du site et de ses bibliothèques web hébergées par CDN.
