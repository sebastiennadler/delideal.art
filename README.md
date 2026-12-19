# delideal.art — site des poèmes de Delideal

Ce README est la **source de vérité** des choix du site. Si une nouvelle instruction le contredit, on met le README à jour d'abord, puis le code.

## Le site en bref
- Adresse : https://delideal.art (domaine OVH, zone DNS → GitHub Pages ; CNAME `www` → sebastiennadler.github.io)
- Hébergement : GitHub Pages, dépôt `sebastiennadler/delideal.art`, branche `main`, racine `/`
- Type : site statique (HTML, CSS, un seul script pour le thème), sans base de données
- Langue : français uniquement pour commencer
- Thèmes : clair (défaut) et sombre, bouton sur chaque page, mémorisé (`delideal-theme`), appliqué avant le rendu

## Principes éditoriaux
1. **Texte brut** : aucune illustration, aucune image. Les textes sont de l'auteur ; le site n'affirme PAS « sans IA » (décision de l'auteur du 28/10/2026 : certains textes ont été retouchés, l'affirmation n'était pas tout à fait vraie). Seules les maquettes musicales IA sont étiquetées comme telles.
2. Les poèmes sont reproduits **à l'identique** ; jamais réécrits, jamais corrigés sans accord explicite de l'auteur.
3. Les textes sont **écrits depuis l'an 2000** et **publiés entre 2014 et 2023** sur poeme-france.com : ne jamais écrire « écrits entre 2014 et 2023 ».
3 bis. Les pages de poèmes ne portent **aucune mention de date ni de source** (le lecteur ne doit pas être interrompu) : dates, liens poeme-france et copies Internet Archive sont réunis sur une seule page **Crédits** (credits.html), liée en pied de page.
4. Tout texte qui n'est pas un poème (présentations, transitions) est de la main de l'auteur ou validé par lui mot à mot.
5. La préface d'Isabelle Jespersen (acrostiche BIPOLAIRE) est conservée telle quelle.
6. Les créations mises en musique par IA (« Ma muse onirique », « Marcher sur un fil », « Méditations »…) sont présentées à part, clairement étiquetées, en second plan par rapport aux textes.

## Structure
```
index.html             accueil « page de titre » : préface d'Isabelle (acrostiche), ouverture (1re strophe du poème-titre), les six parties avec la 1re phrase de leur introduction, cartes PDF/EPUB, soutenir
poemes.html            sommaire : 6 parties (titres choisis par l'auteur dans ses vers, chapeaux validés)
poemes/<slug>.html     une page par texte (50) : texte à l'identique, musique si elle existe ; rien d'autre
credits.html           dates, sources (poeme-france) et copies Internet Archive de tous les textes ; préface ; musiques
le-livre.html          dédicace, préface d'Isabelle (acrostiche), ouverture, les six parties
musique.html           Concerto (piano, mp3), chansons de l'auteur (YouTube @delideal), maquettes IA
soutenir.html          Tipeee (fr.tipeee.com/delidealart), éditeurs, musiciens, contact
mentions-legales.html
outils/build.py        GÉNÈRE toutes les pages ; outils/recueil.json = les textes et leur ordre
partage/carte.png      carte d'aperçu (typographique, 1200×630) pour les partages Facebook/réseaux ; og:image dans chaque page
outils/livre.py        GÉNÈRE livre/marcher-sur-un-fil.pdf (écran, liens actifs), -impression.pdf (A5 recto-verso) et .epub
                       (Chromium/Playwright + pypdf ; polices EB Garamond dans outils/fonts/, licence OFL)
livre/                 le recueil téléchargeable : PDF écran, PDF imprimable, EPUB — régénérés à chaque changement de texte
css/style.css  js/site.js  audio/  CNAME  .nojekyll  robots.txt  sitemap.xml
```

## Règles de travail
1. Claude explique ce qu'il va faire et attend l'accord avant d'agir sur les fichiers.
2. Aucune suppression sans double confirmation explicite ; on déplace dans `Historique/`.
3. Sauvegarde datée dans `../Sauvegardes/` avant tout gros chantier.
4. Chaque modification de `css/` ou `js/` change le numéro de version `?v=AAAAMMJJx` dans les pages.
5. Le push vers GitHub se fait avec l'accord explicite de Sébastien.

## Journal
- 2026-10-28 : zone DNS OVH reconstituée (4 A + CNAME www), dépôt créé, page d'accueil provisoire ; site en ligne en HTTPS.
- 2026-10-29 : recueil complet en ligne (54 textes, 6 parties). Titres de parties choisis par l'auteur : Un jour commence / Éclaire mes nuits / Marcher sur un fil / Enfer, mais dans une poésie / Un chemin / Un espace pour aimer et respirer. Sous-titre : « Fragments de sensibilité bipolaire ». Chapeaux validés. Retirés du site : Conclusion, Postface, 4e de couverture, Note au lecteur. « Ma dernière hospitalisation » conservé, une phrase modifiée à la demande de l'auteur (« Le tout dans un secteur sensible. »). Strophes : découpe de poeme-france.com, alignée sur la version du manuscrit.
- 2026-10-29 (soir) : phase 2 (« moins et mieux ») : 56 textes ; page À propos retirée ; références retirées des pages de poèmes au profit d'une page Crédits unique.
- 2026-10-28 (v14) : mot d'accueil de l'auteur en haut de l'accueil (corrigé par lui) ; recueil téléchargeable en PDF (136 p., A5) et EPUB, générés par outils/livre.py depuis recueil.json — même contenu que le site, aucun texte ajouté ; extrait et paragraphes redondants de l'accueil retirés.
- 2026-10-28 (v15) : partie II renommée « Le désir » (choix de l'auteur) ; PDF/EPUB régénérés.
- 2026-10-28 (v16) : six introductions de partie (première personne, faites des vers de l'auteur, validées mot à mot par lui) remplacent les chapeaux sur la page Poèmes et dans le livre ; anciens chapeaux conservés dans recueil.json (chapeau_court). PDF/EPUB régénérés.
- 2026-10-28 (v17) : deux PDF (écran avec liens actifs vers YouTube, mp3, sources, Tipeee ; imprimable A5 recto-verso) + EPUB avec liens ; page Tipeee ouverte (fr.tipeee.com/delidealart) : lien sur l'accueil, Soutenir (bouton), pied de page et dans le livre.
- 2026-10-28 (v18) : « L'Aube » retirée à la demande de l'auteur (55 textes) ; livre régénéré.
- 2026-10-28 (v19) : carte d'aperçu typographique pour les partages (og:image), à la demande de l'auteur ; Tipeee active (IBAN + PayPal).
- 2026-10-28 (v20) : retrait de toute affirmation « sans IA » (accueil, crédits, livre, carte de partage) à la demande de l'auteur ; les mentions « musique IA » des maquettes restent.
- 2026-10-28 (v21) : refonte visuelle à la demande de l'auteur (« brouillon, pas séduisant ») : accueil en page de titre centrée, préface d'Isabelle et ouverture par le poème-titre à la place du mot d'accueil (jugé « banal » par l'auteur : le texte reste dans l'historique git), sommaire de livre (chiffres romains or, teaser), cartes de téléchargement, liens discrets dans la prose, mesure 36rem, vers en romain, « En musique » en simple ligne ; sommaire des poèmes sur deux colonnes.
- 2026-10-28 (v22) : sommaire des PDF cliquable (liens internes vers chaque texte) ; Soutenir : partenariats illustrations et clips.
- 2026-10-28 (v23) : « À toi » retiré à la demande de l'auteur (54 textes) ; fin de l'introduction VI ajustée ; livre régénéré. L'auteur veut revoir les 6 textes ajoutés le 29/10 (src pf-site-2026-10-29).
- 2026-10-28 (v24) : retour au manuscrit : les 5 textes ajoutés par Claude le 29/10 retirés (Savante indolence, Civilisé ?, Garçon perdu, La vérité des masques, Confiance) ; « Cieux d'été » remis (auteur : « j'aime bien »). 50 textes. Introduction VI ajustée. Livre régénéré.
- 2026-10-28 (v27) : six introductions de partie refaites en vers courts (écrites par Claude avec les images de l'auteur, validées par lui « C'est beaucoup mieux ») ; affichées en vers sur Poèmes et dans le livre ; l'accueil montre le premier vers. Version prose précédente conservée dans recueil.json.
- 2026-10-28 (v28) : liens de partage (Facebook, WhatsApp, X, courriel, copier le lien) sous chaque poème, sur l'accueil, Le livre et Soutenir — simples adresses de partage, aucun script tiers ni traceur.
- 2026-10-28 (v30) : partage « boule de neige » (un mot d'invitation avec les liens) ; livres : page « Pour continuer » et colophon renvoient explicitement vers delideal.art/soutenir.html ; Tipeee renommée « Delideal », bannière en place.
- 2026-10-28 (v31) : maquettes IA référencées précisément (auteur) : « Ma muse onirique » = Ma Muse Onirique + Emporté par le vent ; « Marcher sur un fil » = Marcher sur un fil + Du diable à l'homme ; « Méditations » = les trois méditations. Paroles finales à ajouter quand l'auteur les fournit.
- 2026-10-28 (v32) : paroles des maquettes (données « maquettes » dans recueil.json, fournies par l'auteur) affichées sur la page Musique dans un bloc dépliable, avec les poèmes d'origine ; lien « lire les paroles » sous les poèmes concernés. Ma muse onirique faite ; Marcher sur un fil et Méditations en attente des paroles.
- 2026-10-29 (v35) : chanson IA « Âme rebelle » (fichier fourni par l'auteur, Suno, texte intégral du poème ; mp3 sur le site, ligne ♪ dans le recueil) avec la mention demandée (texte et consignes de style de l'auteur, musique et voix générées) ; note de l'auteur réécrite à partir de sa note poème-france (validée). EPUB retiré du site : il est vendu 0,99 € sur Amazon (carte « EPUB · 0,99 € », lien renseigné via AMAZON dans build.py). Générateur EPUB refait pour Kindle (vers en paragraphes à retrait suspendu, sommaire dans le flux, sans police embarquée, sans page de couverture, sources en liste, crédits en fin, métadonnées) ; l'EPUB Amazon est produit hors dépôt (`python3 outils/livre.py --amazon <fichier> --bordure`).
- 2026-10-29 (v36) : polices EB Garamond servies par le site (plus de Google Fonts : aucune ressource tierce, mentions légales mises à jour) ; favicon (SVG + PNG + icône Apple) ; page 404 ; données structurées schema.org/Book sur l'accueil et Le livre (offre Amazon ajoutée automatiquement dès que AMAZON est renseigné). Livre soumis sur KDP le 29/10 (en cours de révision, 0,99 €).
- 2026-10-29 (v37) : compteur de fréquentation GoatCounter (delideal.goatcounter.com ; sans cookie ni identifiant, compte créé par l'auteur) sur toutes les pages ; mentions légales mises à jour en conséquence.
- 2026-10-31 (v38) : le livre est en ligne sur Amazon (ASIN B0HPXCFGB5, 0,99 €) : lien renseigné (AMAZON) → carte « EPUB · 0,99 € » cliquable sur l'accueil et Le livre, phrase « le prix d'un café, pour des heures d'écriture » (accueil, Le livre, Soutenir), offre dans les données structurées. Carte de partage servie sous une nouvelle adresse (partage/carte-2026-10-28.png, l'ancienne gardée) pour que les réseaux cessent d'afficher l'ancienne version mise en cache (« sans une ligne d'IA ») ; dernières formules « sans intelligence artificielle » retirées de la page Musique (piano). Script GoatCounter en adresse absolue. Soutenir et accueil : les coûts (site, matériel pour la musique, heures) et le premier but, rentrer dans ses frais (mots de l'auteur).
- 2026-10-31 (v39) : « Ma dernière hospitalisation » : une phrase retirée à la demande de l'auteur (conservée dans recueil.json, clé « retires ») ; site et PDF régénérés. Générateur EPUB v2 préparé (pas encore envoyé à Amazon) : page « Les musiques » avec toutes les chansons et les paroles complètes, sources allégées (le détail reste sur credits.html), page de fin façon quatrième de couverture ; données « chansons » (Chanson de mes démons, Si ton tableau est noir : paroles à fournir).
- 2026-10-31 (v41) : introduction de la partie V réécrite (demande de l'auteur : la première version, collage de vers, n'avait pas de sens) : « Après la chute, il faut bien imaginer une suite… » ; répercutée sur le site, les deux PDF, la description Amazon et le Kindle v3, envoyé sur KDP le 31 octobre (mise à jour en cours de révision).
- 2026-10-31 (v40) : retour aux titres de parties du manuscrit (demande de l'auteur) ; « Ma dernière hospitalisation » retirée (site, PDF, Kindle : 49 textes) ; chansons « Chanson de mes démons » et « Si ton tableau est noir » retirées (site et Kindle) ; références : une ligne discrète sous chaque poème (date, poème-france, copie d'archive), page Crédits condensée, plus de tableau ; page Musique refaite (un bloc par chanson, texte complet visible) et section « Les chansons » sur l'accueil ; « Exergue » pour la citation ; PDF : page « Les musiques », sources allégées, ligne de source sous chaque poème ; Kindle v2 (mêmes contenus + quatrième de couverture) préparé pour remplacer le fichier sur KDP ; description Amazon mise à jour.
- 2026-12-17 (v68) : album « Marcher sur un fil » finalisé sur YouTube (neuf clips publiés le 17 décembre, dans un nouvel ordre, des plus douces aux plus rugueuses) : page Musique, accueil, lignes ♪ sous les poèmes et PDF mènent aux nouveaux clips, dans l’ordre de l’album ; « Délirusions » devient « Éclaire mes nuits ! » (titre choisi par l’auteur) : la voix d’homme passe en premier, la voix de femme reste en « autre version » (YouTube et plateformes), le vote est conservé, l’ancre #chanson-delirusion ne change pas ; nouvelle chanson de clôture « Émetteur ? » (« Émetteur ? » + « Enfer, mais dans une poésie » ; mp3 et paroles sur le site) ; tuiles de l’accueil sur trois colonnes, nouvelles images pour « Nuit d’ivresse » et « Émetteur ? ». Les anciens liens sont gardés dans recueil.json (clé « clips_precedents_2026-12-17 ») : les anciennes vidéos restent sur la chaîne.
- 2026-12-17 (v69) : page « L’album » (album.html, adresse courte delideal.art/album : celle que l’on donne sur Facebook et Instagram, où le lien d’un Reel ne s’ouvre pas) : bouton vers la liste YouTube de l’album, les neuf chansons dans l’ordre avec « écouter » (le clip) et « le texte » (page Musique), plateformes, mention des maquettes, renvoi vers les poèmes ; accueil : le second bouton du haut devient « Écouter l’album » (« Le Lac en Hiver » reste à la une) ; page Musique : une ligne vers l’album ; styles en version 20261217b. Textes de la page validés par l’auteur sur aperçu.
- 2026-12-17 (v70) : commentaires techniques nettoyés (feuille de style, générateur, README), à la demande de l’auteur ; aucun changement visible ; styles en version 20261217c.
- 2026-12-17 (v71) : référencement, sans changement visible sur les pages : données structurées « album » (MusicAlbum et ses neuf titres) sur album.html et musique.html, la fiche pointant vers album.html ; textes de remplacement des 18 images de chansons (accueil, album) ; descriptions de l’accueil, de Musique et de l’album ramenées sous 160 caractères ; type de page « music.album » pour l’album.
- 2026-12-17 (v72) : les deux PDF gagnent une page « L’album », juste après le sommaire : l’adresse delideal.art/album (lien actif dans le PDF à lire), son code QR (dessin fixe outils/qr-album.svg, lu et vérifié) et le renvoi aux paroles (« Les musiques », avec son numéro de page) ; PDF à lire : 152 pages ; PDF à imprimer : toujours 158 pages (la page prend la place d’une page blanche) ; page « Le livre » mise à jour.
- 2026-12-19 (v73) : la chanson « Éclaire mes nuits ! » prend l’adresse `musique.html#chanson-eclaire-mes-nuits` (elle portait encore son ancien nom technique, « delirusion ») ; l’ancienne adresse `#chanson-delirusion` reste active sur la même fiche (clé `anciens_slugs` de recueil.json), pour que les liens déjà diffusés (Kindle en vente, descriptions YouTube, partages) arrivent toujours au bon endroit ; image `img/eclaire-mes-nuits.jpg` (l’ancienne `img/delirusion.jpg` est gardée) ; le fichier audio et les compteurs de statistiques gardent leur nom ; aucun changement de texte visible sur le site ; les deux PDF sont inchangés (mêmes pages, même texte) ; version vendue (Kindle) : la page de fin ne renvoie plus vers la page « soutenir » mais vers la page Contact, à la demande de l’auteur.
- 2026-12-19 (v74) : vignette d’« Éclaire mes nuits ! » remplacée (accueil et page de l’album) par une image du clip en ligne sur YouTube (la plage, la mer et la lune), à la demande de l’auteur : l’ancienne, un personnage au crayon, datait de « Délirusions » ; styles et images en version 20261219a.
