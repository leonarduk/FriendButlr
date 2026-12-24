---
title: Politique de confidentialité de FriendButlr
permalink: /fr/privacy/
lang: fr
description: "FriendButlr's privacy policy: no account, no FriendButlr server, no analytics or advertising. Your notebook stays on your device."
---

[English](../../privacy/) · [Deutsch](../../de/privacy/) · [Español](../../es/privacy/) · **Français** · [Português](../../pt/privacy/)

# Politique de confidentialité de FriendButlr

> Cette traduction est fournie pour vous aider. Seule la version anglaise fait foi, et cette traduction peut ne pas refléter ses dernières modifications.

Dernière mise à jour : 24 décembre 2026. Ce texte décrit FriendButlr 0.2.3.

## La confidentialité en bref

- Pas de compte, et pas de serveur FriendButlr.
- Pas de statistiques d’utilisation, pas de publicité, pas de rapports de plantage.
- Le code de l’app lui-même n’envoie aucune requête sur le réseau. Une copie venant
  d’une boutique d’applications demande à cette boutique si vous l’avez achetée, et le prix.
- Votre carnet reste sur votre appareil. Quelque chose n’en sort que lorsque
  vous l’envoyez : vous exportez une sauvegarde ou un fichier de synchronisation, ou vous appuyez
  sur un bouton comme Appeler ou Voir sur une carte. La sauvegarde propre à votre
  appareil peut aussi l’inclure.

Comment le vérifier, plutôt que de nous croire sur parole :

- Lisez [les autorisations Android](#autorisations-sur-android) : chacune de celles que l’app déclare
  y figure, avec la raison pour laquelle elle est nécessaire.
- Ouvrez un fichier de sauvegarde. Sauf si vous avez défini un mot de passe de sauvegarde, c’est du JSON lisible,
  dans [un format documenté](../backup-format/).
- Coupez le réseau (mode avion) et utilisez l’app Android ou Windows.
  Elle continue de fonctionner, car elle n’a besoin d’aucun serveur.
- Le code source n’est pas public pour le moment : vous ne pouvez donc pas encore
  le lire vous-même.

La politique complète ci-dessous fait référence ; chaque ligne ci-dessus y est expliquée.

## Résumé

FriendButlr garde votre carnet sur l’appareil sur lequel vous l’utilisez. Il n’y a ni compte
ni serveur FriendButlr. FriendButlr ne contient ni statistiques d’utilisation, ni publicité, ni rapports
de plantage, et aucune partie de son code n’envoie vos données où que ce soit. Vos données ne quittent
l’appareil que lorsque vous exportez un fichier de sauvegarde et l’envoyez vous-même quelque part,
ou lorsque la sauvegarde propre à votre appareil les inclut (voir « Sauvegarde système d’Android »).

## Ce que FriendButlr enregistre

Uniquement ce que vous saisissez ou importez :

- Les personnes : le nom (avec prénom et nom de famille), le groupe (et les autres groupes dont elles font aussi partie), et, si vous les ajoutez, un numéro de téléphone, une adresse e-mail,
  une adresse postale, le fuseau horaire où elles vivent,
  des notes libres sur la personne, votre proximité avec elle (un niveau que vous choisissez),
  et la fréquence à laquelle vous voulez prendre de ses nouvelles.
  Le fait que vous ayez mis ses rappels en pause ou que vous les ayez reportés, et depuis quand, est
  enregistré avec elle.
- Les dates à retenir pour chaque personne, comme les anniversaires. Quand vous
  en marquez une comme notée dans À venir, le jour est enregistré avec elle.
- Votre historique d’appels, de rendez-vous, de messages et de notes pour chaque personne,
  y compris le texte que vous avez dicté (voir « Dicter une note »). Les enregistrements audio ne sont pas
  conservés.
- Les recommandations que chaque personne vous a faites.
- Les infos que vous épinglez sur une personne, comme le prénom de son conjoint ou une idée de cadeau.
- Les liens que vous créez entre deux personnes : qu’elles sont de la même famille, amies ou (ex-)collègues, ou
  qu’elles se connaissent.
- Une photo d’une personne, si vous en ajoutez une ou si elle se trouve dans un fichier de contacts que vous
  importez.
- Les étiquettes que vous inventez et attribuez à des personnes, comme une chorale ou une rue. Elles sont
  conservées avec le reste du carnet, incluses dans les sauvegardes, et écrites dans
  les fichiers de contacts que vous exportez (vCard et CSV) avec le groupe.
- Les types de contact que vous ajoutez ou renommez pour cet historique, comme « Appel vidéo »,
  et si chacun compte comme un contact. Ils sont conservés et sauvegardés
  comme le reste du carnet.
- Les infos que vous avez indiquées comme inutiles pour quelqu’un dans Vérifier les fiches,
  par exemple pas d’e-mail pour une personne qui ne l’utilise pas. Conservées et sauvegardées comme
  le reste du carnet.
- Les rendez-vous que vous prévoyez : la date et, si vous les ajoutez, une heure, un lieu et une note,
  ainsi que les personnes qui viennent et, si vous tenez une liste d’invités, si vous avez invité
  chaque personne et ce qu’elle a répondu (saisi par vous : rien ne leur est envoyé). Conservés
  et sauvegardés comme le reste du carnet. Le
  jour venu, le rappel affiche les noms et le lieu, sauf si le verrouillage de l’app est activé.
  Ajouter à l’agenda met un rendez-vous prévu dans un fichier d’agenda (voir « Sauvegardes et export »).
- Les rappels pour organiser un rendez-vous (Me rappeler d’organiser) et les rappels généraux
  au sujet de quelqu’un (Me rappeler, par exemple « Lui souhaiter un joyeux Noël ») : la personne
  concernée, le jour du rappel, et une note (facultative pour un rappel pour
  organiser ; pour un rappel général, ce qu’il y a À faire). Conservés et sauvegardés comme le reste
  du carnet. Le jour venu, le rappel affiche les noms et la note, sauf si
  le verrouillage de l’app est activé. Ajouter à l’agenda, dans À venir, en met un dans un fichier d’agenda
  (voir « Sauvegardes et export ») ; l’export des dates ne les inclut pas.

Dans un navigateur et dans l’app Windows, FriendButlr enregistre aussi la date à laquelle il vous a
montré des rappels pour la dernière fois, afin de ne les montrer qu’une fois par jour.
Il retient aussi la façon dont vous avez trié la liste Personnes la dernière fois, et si vous avez laissé
son panneau Filtres ouvert, sur cet appareil uniquement.
Sur chaque appareil, il enregistre le jour où l’app a été ouverte pour la dernière fois (et la fois
d’avant), sur cet appareil uniquement, pour qu’après une absence la page À venir commence par quelques
personnes plutôt que par tout le monde ; ce n’est pas inclus dans les sauvegardes et ne se synchronise pas.
Il enregistre aussi le jour où une sauvegarde y a été restaurée ou importée pour la dernière fois,
pour que ce qu’elle apporte ne soit pas accueilli comme un retour après une absence, et la date de
première utilisation de l’app sur cet appareil, pour que le rappel de sauvegarde compte à partir de là ;
les deux restent sur cet appareil uniquement, ne sont pas inclus dans les sauvegardes et ne se synchronisent pas.
Si vous choisissez une langue dans Paramètres, il retient ce choix, sur cet appareil
uniquement ; sinon, il lit la langue réglée sur l’appareil. Toutes les
traductions de l’app font partie de l’app : aucune n’est téléchargée.
Si vous choisissez une taille du texte dans Paramètres, il retient ce choix de la même façon,
sur cet appareil uniquement ; ce n’est pas inclus dans les sauvegardes et ne se synchronise pas.
La recherche se fait sur l’appareil, dans le carnet qui s’y trouve déjà ; ce que vous recherchez
n’est ni enregistré ni envoyé nulle part.

Si vous activez le verrouillage de l’app, FriendButlr enregistre ses réglages dans le même espace de stockage
local que le reste de l’app : une empreinte salée et irréversible de votre code PIN (jamais le
code PIN lui-même), le délai avant le verrouillage, si le déverrouillage biométrique est activé, un identifiant
pour l’identifiant Windows Hello ou du navigateur si vous en utilisez un, et le nombre de
codes PIN erronés récents. Ces éléments ne font pas partie des fichiers de sauvegarde. FriendButlr ne voit ni
n’enregistre jamais votre empreinte digitale ou votre visage : c’est l’appareil qui les vérifie et qui répond à FriendButlr
oui ou non.

## Où c’est enregistré

- **Dans un navigateur, ou installé depuis un navigateur** : dans l’espace de stockage de ce navigateur pour
  le site depuis lequel FriendButlr est servi.
- **App Android** : dans l’espace de stockage privé de l’app sur le téléphone.
- **App Windows** : dans votre profil utilisateur Windows, sous `%APPDATA%\FriendButlr`.

FriendButlr ne chiffre pas lui-même ces données. Elles sont protégées par ce qui
protège l’appareil : son verrouillage d’écran, le chiffrement de son disque et votre compte
utilisateur.

Un navigateur peut effacer l’espace de stockage d’un site quand vous effacez vos données de navigation, et
certains navigateurs le font pour les sites qui n’ont pas été ouverts depuis un moment. Exportez une
sauvegarde si votre carnet compte pour vous.

## Comptes, serveurs et statistiques

Il n’y en a pas. FriendButlr n’a pas de connexion à un compte, pas de serveur qui reçoit des données, et pas de
code de statistiques d’utilisation, de publicité, de rapports de plantage ou de suivi. Les personnes qui créent
FriendButlr ne peuvent pas voir votre carnet et ne pourraient le remettre à personne.

FriendButlr est payant après un essai gratuit. Une copie de Google Play ou du
Microsoft Store demande à cette boutique si vous avez acheté la version
complète, et son prix : à l’ouverture, quand vous ouvrez les Paramètres, et quand
vous appuyez sur Acheter ou Restaurer l’achat. La boutique répond à partir de votre propre compte, selon sa propre
politique de confidentialité. FriendButlr n’envoie rien d’autre avec cette
question, et rien de votre carnet. Une copie qui ne vient pas d’une boutique ne
demande rien. Le jour où l’essai a commencé, et le fait qu’un achat a été
trouvé, sont conservés sur l’appareil uniquement, et ne figurent ni dans les
sauvegardes ni dans le fichier de synchronisation.

Dans la copie du Microsoft Store, FriendButlr interroge Windows, et Windows
interroge Microsoft par internet, avec le compte Microsoft que vous utilisez
dans la boutique. Vous payez dans la fenêtre de la boutique elle-même.
FriendButlr apprend seulement si l’achat a abouti : il ne voit jamais votre nom,
votre compte ni votre moyen de paiement.

## Connexions réseau

Le code de FriendButlr lui-même n’envoie aucune requête sur le réseau. Le logiciel dans lequel il fonctionne
en envoie quelques-unes :

- **Dans un navigateur** : le navigateur télécharge les fichiers de l’app depuis le site qui
  l’héberge, et vérifie sur ce site s’il existe une version plus récente quand vous ouvrez l’app.
  L’hébergeur voit ce que voit n’importe quel site web, comme votre adresse IP et le type de
  navigateur. Rien de votre carnet ne figure dans ces requêtes. FriendButlr n’est pas encore hébergé
  sur un site public.
- **App Android** : les fichiers de l’app sont dans l’app, donc rien n’est
  téléchargé quand elle fonctionne.
- **App Windows** : les fichiers de l’app sont dans l’app, et elle ne se met pas à jour
  toute seule. Dans la copie du Microsoft Store, Windows interroge la boutique sur
  votre achat et le prix, comme décrit plus haut. Elle repose sur Electron, qui inclut le moteur de navigateur
  Chromium. Le correcteur orthographique de Chromium peut télécharger un fichier de dictionnaire pour votre
  langue depuis les serveurs de Google. Cette requête ne contient pas ce que vous
  tapez. Cela n’a pas été mesuré sur un PC Windows.

Les boutons Appeler, Écrire et E-mail transmettent ce numéro de téléphone ou cette adresse
e-mail, et rien d’autre, à l’application de téléphone, de messagerie ou d’e-mail de votre appareil quand vous appuyez dessus.
Ce que vous dites ou écrivez ensuite se passe dans cette application : cette app n’envoie,
ne lit ni ne voit vos appels, messages ou e-mails, et ne demande aucune autorisation pour cela.
Ensuite, elle vous propose de noter l’échange ; rien n’est enregistré à moins que vous ne choisissiez
« Noter ». Écrire n’apparaît que sur Android, iPhone et iPad.

Une adresse postale est conservée sur l’appareil, ainsi que dans les sauvegardes et le fichier de synchronisation,
comme les autres informations d’une personne ; elle est écrite dans les fichiers de contacts que vous exportez
(vCard et CSV). Voir sur une carte, sous l’adresse, transmet cette adresse à une
application de cartes quand vous appuyez dessus : sur Android, l’application de cartes que vous avez ; sur un
iPhone ou un iPad, Apple Plans ; ailleurs, le site web d’OpenStreetMap dans votre
navigateur, qui reçoit alors l’adresse sous forme de recherche. Rien n’est transmis
si vous n’appuyez pas dessus.

Le fuseau horaire d’une personne, si vous en choisissez un, est conservé comme ses autres informations.
La liste des fuseaux vient de votre appareil, la suggestion à partir d’un pays est
intégrée à l’app, et l’heure qu’il est chez la personne est calculée sur
l’appareil : rien n’est recherché en ligne. Il n’est pas écrit dans les fichiers
de contacts exportés.

## Autorisations sur Android

L’app Android déclare ces autorisations et aucune autre. Elle ne demande
ni votre position, ni l’appareil photo, ni vos fichiers, ni votre journal d’appels, et elle ne peut pas modifier vos
contacts. Elle ne demande le micro que si vous utilisez la dictée.

- `INTERNET` : déclarée par le framework avec lequel l’app est construite (Capacitor),
  qui affiche l’app dans une vue web. Le code de FriendButlr ne l’utilise pour rien envoyer ni
  récupérer.
- `READ_CONTACTS` : facultative, et uniquement pour importer des personnes depuis les contacts
  du téléphone. Android vous la demande quand vous touchez « Importer depuis ce téléphone »,
  et pas avant. Voir « Importer depuis les contacts de votre téléphone ». L’autorisation
  de modifier les contacts (`WRITE_CONTACTS`) n’est pas déclarée.
- `RECORD_AUDIO` : facultative, et uniquement pour dicter une note. Android vous la demande
  la première fois que vous touchez Dicter, et pas avant. La parole est transformée
  en texte sur le téléphone et aucun enregistrement n’est conservé. Voir « Dicter une note ».
- `POST_NOTIFICATIONS` : pour afficher les rappels. Android vous la demande quand vous
  activez les rappels dans Paramètres, et pas avant.
- `SCHEDULE_EXACT_ALARM` : pour qu’un rappel arrive à l’heure que vous avez choisie et non un peu
  plus tard. Sur Android 14 et versions ultérieures, elle est désactivée tant que vous ne l’autorisez pas ; FriendButlr
  propose un bouton pour cela dans Paramètres et n’ouvre pas l’écran du système
  sans que vous le demandiez. Sans elle, un rappel arrive quand même, mais peut être en décalage.
- `RECEIVE_BOOT_COMPLETED` : pour remettre en place vos rappels programmés après le
  redémarrage du téléphone, et pour faire passer le widget de l’écran d’accueil au bon jour. Les
  mêmes étapes s’exécutent après une mise à jour de l’app.
- `WAKE_LOCK` : pour qu’un rappel puisse être délivré pendant que le téléphone est en veille.
- `USE_BIOMETRIC` : pour demander à Android de vérifier votre empreinte digitale ou votre visage quand vous
  choisissez le déverrouillage biométrique pour le verrouillage de l’app. Android fait la vérification et ne donne à
  FriendButlr qu’un oui ou un non.

`WAKE_LOCK`, `SCHEDULE_EXACT_ALARM`, `RECEIVE_BOOT_COMPLETED` et
`POST_NOTIFICATIONS` proviennent du composant de notifications qu’utilise FriendButlr
(`@capacitor/local-notifications`). Les composants utilisés pour transmettre un fichier à
la feuille de partage (`@capacitor/filesystem`, `@capacitor/share`) ne déclarent aucune
autorisation.

FriendButlr vérifie aussi si l’optimisation de la batterie d’Android s’applique à lui, pour
vous signaler dans Paramètres quand elle risque de retenir des rappels, et peut ouvrir sa propre
page dans les paramètres d’Android pour que vous la changiez. Aucune de ces deux actions ne nécessite d’autorisation,
et FriendButlr ne demande pas à en être exempté.

## Autorisations dans un navigateur et sur Windows

FriendButlr demande l’autorisation d’afficher des notifications quand vous activez les rappels.
Dans un navigateur qui propose la dictée (voir « Dicter une note »), le navigateur demande
l’accès au micro la première fois que vous touchez Dicter. FriendButlr ne demande rien
d’autre.

L’app Windows peut démarrer quand vous ouvrez votre session Windows et attendre près de l’horloge
sans fenêtre, pour que les rappels arrivent sans que vous ayez à l’ouvrir. C’est désactivé tant que
vous ne l’activez pas dans Paramètres. L’activer ajoute FriendButlr à vos propres applications de démarrage
Windows (une entrée nommée FriendButlr, visible dans Paramètres Windows, Applications,
Démarrage) ; la désactiver, ou désinstaller l’app, la retire. Pendant qu’il attend, FriendButlr
fait ce qu’il fait quand il est ouvert, et rien de plus : il lit votre carnet sur le
PC pour préparer les rappels du jour, et n’envoie aucune requête sur le réseau.

## Widget de l’écran d’accueil (Android)

Si vous ajoutez le widget de FriendButlr à votre écran d’accueil, il affiche les prochaines personnes
dont prendre des nouvelles et les dates à venir. Le widget ne peut pas lire votre carnet :
c’est pourquoi, chaque fois que vos données changent et au démarrage de l’app, FriendButlr écrit pour lui une
courte liste dans l’espace de stockage privé de l’app sur le téléphone : pour chacune des
six semaines à venir, les noms (ou initiales) et les occasions à afficher ce jour-là, et
un identifiant pour chaque personne, afin qu’un appui l’ouvre. Rien n’est envoyé en ligne. La
liste est remplacée à chaque fois, supprimée avec l’app, et exclue de la
sauvegarde des données de l’app faite par Android.

Un écran d’accueil peut être vu par toute personne qui peut voir le téléphone. Dans Paramètres, Widget de
l’écran d’accueil, vous pouvez afficher des initiales au lieu des noms ; la liste ne contient alors aucun
nom, et le libellé d’une date n’est affiché que s’il s’agit d’un mot simple comme
Anniversaire ou Anniversaire de mariage ; sinon, il indique « Une date », car un libellé que vous avez saisi
pourrait nommer quelqu’un. Tant que le verrouillage de l’app est activé, la liste ne contient rien sur personne et le
widget indique seulement que FriendButlr est verrouillé. Le bouton « Nouvelles prises » du widget ouvre
l’app pour noter l’échange, donc le verrouillage de l’app s’applique toujours. Le réglage
du widget est conservé sur cet appareil et ne fait pas partie d’une sauvegarde.

## Rappels

Les rappels sont créés sur l’appareil à partir de vos propres données. Aucun serveur ne les
envoie. Sur un téléphone, ils sont confiés au service d’alarmes du système jusqu’à un an
à l’avance : le nom et l’occasion de chacun sont donc conservés par le système jusque-là. Un
rappel affiche le nom de la personne et l’occasion : il peut donc être lu sur l’écran
de verrouillage par toute personne qui peut voir l’appareil. Si vous activez le verrouillage de l’app, les rappels
indiquent seulement que vous avez un rappel, sans nom ni occasion, et les rappels
déjà affichés à l’écran sont effacés. Les rappels que conserve le service d’alarmes du téléphone
sont réécrits avec le texte générique quand vous activez le verrouillage. Le verrouillage
de l’app ne chiffre pas votre carnet : il empêche quelqu’un d’utiliser l’app, pas
quelqu’un qui peut lire les fichiers de l’appareil.

## Dicter une note

Facultatif. Là où il est proposé, un bouton Dicter sous « Noter un échange »
transforme ce que vous dites en texte dans le champ de note, que vous pouvez corriger avant
d’enregistrer. FriendButlr n’utilise la reconnaissance vocale que là où elle fonctionne sur votre appareil, si bien
que votre voix n’est envoyée nulle part. Il ne se rabat jamais sur un service de reconnaissance vocale
en ligne. Aucun enregistrement n’est conservé : le système de reconnaissance remet du texte à FriendButlr, et seul le
texte que vous enregistrez est conservé.

- **Android 12 et versions ultérieures** : FriendButlr utilise la reconnaissance vocale d’Android sur l’appareil.
  Si le pack vocal de votre langue n’est pas sur le téléphone, FriendButlr vous le signale et
  propose un bouton pour le télécharger via Android ; ce téléchargement provient
  du service vocal de votre téléphone (celui de Google sur la plupart des téléphones), ne contient rien de ce que
  vous dites, et n’a lieu que si vous appuyez sur le bouton. Aux versions plus anciennes d’Android, on peut seulement
  demander de préférer la reconnaissance hors ligne, ce qu’elles peuvent ignorer : FriendButlr
  n’y propose donc pas la dictée.
- **Dans un navigateur** : proposée seulement si le navigateur prend en charge une reconnaissance vocale
  que la norme web oblige à fonctionner sur l’appareil, et s’il dispose du pack
  de langue pour votre langue. Sinon, la reconnaissance vocale du navigateur pourrait envoyer
  votre voix aux serveurs de son éditeur : FriendButlr ne la propose donc pas. Chrome sur un
  ordinateur peut proposer de télécharger une fois le pack de langue depuis Google ; ce
  téléchargement ne contient rien de ce que vous dites.
- **App Windows et iPhone** : non proposée. L’app Windows ne dispose d’aucun système de reconnaissance
  vocale dont on soit sûr qu’il fonctionne sur l’ordinateur, et elle refuse
  l’accès au micro.

La dictée s’arrête quand vous quittez l’app ou qu’elle se verrouille : le micro ne reste donc pas
ouvert en arrière-plan. Là où la dictée n’est pas proposée, « Pourquoi ne puis-je pas
dicter ? », sous le champ de note, en donne la raison. Vous pouvez retirer l’autorisation d’accès au micro à tout moment dans
les paramètres de votre appareil ou de votre navigateur. Cela n’a pas encore été testé sur un téléphone
ni avec la reconnaissance sur l’appareil d’un navigateur.

## Importer des contacts depuis un fichier

Vous pouvez importer des personnes depuis un fichier vCard ou CSV exporté de Google
Contacts, Outlook ou iCloud. FriendButlr lit le fichier sur l’appareil. Il ne
se connecte pas à ces services, n’envoie pas le fichier en ligne, et ne modifie ni
le fichier ni votre carnet d’adresses. Importer depuis un fichier ne lit jamais
les contacts du téléphone lui-même.

## Importer vos amis Facebook

Vous pouvez importer votre liste d’amis depuis le fichier que vous fournit « Télécharger vos
informations » de Facebook (le fichier .zip, ou le fichier JSON des amis qu’il contient).
FriendButlr lit le fichier sur l’appareil. Il ne se connecte pas à Facebook,
ne contacte ni Facebook ni aucun autre service, et n’envoie pas le fichier en ligne. Dans un fichier .zip, il
n’ouvre que la liste d’amis ; les photos, les messages et tout le reste de
l’archive ne sont pas lus.

De cette liste, FriendButlr ne garde que ce que vous choisissez d’importer : le nom de
chaque ami et le mois où vous êtes devenus amis sur Facebook, enregistré comme
info épinglée (« Ami Facebook depuis »). Rien n’est enregistré tant que vous n’avez pas confirmé,
et le fichier lui-même n’est pas conservé.

## Importer depuis les contacts de votre téléphone

App Android uniquement, et facultatif. FriendButlr fonctionne parfaitement sans.

FriendButlr ne demande l’autorisation d’accès aux contacts que lorsque vous touchez « Importer depuis ce
téléphone ». Si vous l’accordez, FriendButlr lit vos contacts une seule fois, sur votre téléphone, pour
vous montrer une liste. Seules les personnes que vous cochez sont copiées dans FriendButlr : leur nom,
un numéro de téléphone, une adresse e-mail, une adresse postale (celle du domicile si
elle est indiquée), leur date d’anniversaire, ainsi que leur entreprise et leurs notes.

FriendButlr ne relit pas vos contacts à moins que vous ne relanciez l’import. Il
ne les lit jamais en arrière-plan, et il ne modifie, n’ajoute ni ne supprime jamais
quoi que ce soit dans votre carnet d’adresses. Rien de ce qu’il lit n’est envoyé en ligne ni ailleurs.

Si vous refusez l’autorisation, rien n’est lu et l’import depuis un fichier fonctionne
toujours. Vous pouvez retirer l’autorisation à tout moment dans les Paramètres d’Android,
sous Applications, FriendButlr, Autorisations. Les personnes que vous avez déjà importées restent dans
FriendButlr jusqu’à ce que vous les supprimiez.

Cela n’a pas encore été testé sur un téléphone.

## Photos

Vous pouvez donner une photo à une personne sur sa page Modifier, en choisissant une image ou,
sur un téléphone ou une tablette, en en prenant une. FriendButlr ne demande aucune autorisation pour
cela. Il utilise le sélecteur et l’appareil photo du système, qui ne s’ouvrent que lorsque vous
touchez Choisir une photo ou Prendre une photo. L’app Android ne déclare pas les autorisations d’appareil photo
ni de stockage ; l’app iPhone décrit son utilisation de l’appareil photo, et iOS vous pose la question
la première fois que vous prenez une photo.

FriendButlr réduit l’image sur l’appareil à un carré de 256 sur 256 pixels
au maximum et l’enregistre à nouveau comme un nouveau JPEG. Cette copie ne garde que l’image :
la position, l’heure de la prise de vue, les caractéristiques de l’appareil photo et toutes les autres
métadonnées de l’original sont écartées. L’original n’est pas conservé.
Quand vous prenez une photo dans l’app Android, l’application d’appareil photo enregistre d’abord
l’image en taille réelle, avec la position éventuellement enregistrée par l’appareil photo, dans le
dossier propre à FriendButlr dans le stockage du téléphone (sous `Android/data`, pas dans votre
galerie), pour que FriendButlr puisse la lire. FriendButlr supprime ce fichier dès qu’il
a fait sa petite copie, et supprime tout fichier de ce genre resté en place (par exemple
après une photo annulée, ou si l’app a été fermée entre-temps) chaque fois que
l’app démarre ou que les boutons photo s’affichent. D’ici là, il pourrait être inclus
dans la sauvegarde propre à Android (voir « Sauvegarde système d’Android »). Cela n’a pas encore été
vérifié sur un téléphone.

L’import d’un fichier vCard conserve une photo contenue dans le fichier (une photo de plus
d’environ 1,5 Mo est ignorée). Quand un fichier contient plus de 200 photos, vous pouvez
choisir de ne pas les importer. Un fichier de contacts peut
aussi indiquer une photo sous forme d’adresse web (Google Contacts le fait) ; FriendButlr
les ignore et ne les télécharge jamais, car cela révélerait à ce
serveur qui vous importez. Les photos figurent dans les sauvegardes, dans le fichier de synchronisation et dans
l’export vCard, et nulle part ailleurs. Retirer une photo fait réapparaître les
initiales de la personne.

## Sauvegardes et export

Exporter une sauvegarde écrit tout votre carnet, photos comprises, dans un seul fichier et le transmet à la
feuille de partage de votre appareil ou l’enregistre comme téléchargement. Le fichier n’est pas chiffré,
sauf si vous définissez un mot de passe de sauvegarde (voir « Sauvegardes automatiques »). Où il va
ensuite, c’est vous qui choisissez, et quiconque a le fichier peut le lire s’il n’est pas
chiffré. Le format est décrit dans
[le format du fichier de sauvegarde](../backup-format/).

Exporter vers d’autres applications (Paramètres) écrit des fichiers de contacts et d’agenda de la même
façon. Le fichier d’agenda des dates contient aussi chaque rendez-vous que vous avez prévu et qui
est encore à venir : les personnes qui viennent, le lieu et la note.

Ajouter à l’agenda écrit un fichier d’agenda (`.ics`) pour un seul élément :

- un rendez-vous prévu : les noms des personnes concernées, la date et l’heure, le
  lieu et la note ;
- un anniversaire ou une autre date, depuis À venir : le nom de la personne, ce que représente la date
  et son jour, répété chaque année (comme cette date dans le fichier d’agenda
  des dates) ;
- un rappel pour prendre des nouvelles, depuis À venir : le nom de la personne et le jour prévu ;
- un rappel pour organiser un rendez-vous, depuis À venir : les noms des personnes
  concernées, son jour et sa note ;
- un rappel général, depuis À venir : sa note (ce qu’il y a à faire), les noms des
  personnes concernées et son jour.

Aucun numéro de téléphone, aucune adresse e-mail ou postale, ni aucune autre information n’y figure. Chaque fichier
contient aussi un rappel à votre heure des rappels, le jour même. Il n’est créé que lorsque vous
touchez Ajouter à l’agenda, jamais de lui-même. Il passe ensuite par la feuille de
partage de votre appareil ou est enregistré comme téléchargement : il ne quitte donc FriendButlr que lorsque vous
le partagez ou l’ouvrez, et il arrive alors dans l’application ou l’agenda de votre choix, qui
le conserve selon ses propres conditions. Le nom du fichier n’indique que le type d’élément
et la date, jamais un nom de personne.

Importer une sauvegarde lit un fichier sur l’appareil et le fusionne avec le carnet.
Restaurer une sauvegarde fait de même et rétablit aussi ce que vous avez supprimé
depuis que la sauvegarde a été faite.

## Sauvegardes automatiques

Dans les apps Windows et Android, vous pouvez choisir un dossier dans Paramètres, Sauvegardes.
FriendButlr y enregistre alors un fichier de sauvegarde de lui-même, au plus une fois par jour et seulement
quand l’app est ouverte, et garde les cinq fichiers automatiques les plus récents, en supprimant
les plus anciens qu’il a enregistrés. Il ne touche jamais aux autres fichiers du dossier, y compris
les sauvegardes que vous avez exportées vous-même. Le dossier est celui que vous choisissez avec le
sélecteur de dossiers de votre appareil ; FriendButlr ne peut écrire que dans ce dossier et n’obtient aucun autre
accès à votre stockage. FriendButlr n’envoie pas les fichiers en ligne. Si le dossier est
synchronisé par votre propre espace de stockage en ligne, ce service les copie, selon ses conditions et
non selon cette politique.

Paramètres indique quand la dernière sauvegarde a été faite et vous prévient quand elle est ancienne. Dans un
navigateur, qui ne peut pas écrire seul dans un dossier, il vous est rappelé d’exporter.

Vous pouvez définir un mot de passe de sauvegarde. Les sauvegardes, exportées comme automatiques, sont alors
chiffrées avec lui sur l’appareil (PBKDF2-HMAC-SHA-256 et AES-256-GCM). Le
mot de passe n’est pas enregistré et ne peut pas être récupéré : si vous l’oubliez, ces fichiers
ne pourront pas être ouverts. L’appareil conserve la clé tirée du mot de passe pour que
les sauvegardes automatiques puissent être chiffrées, ce qui protège les fichiers une fois qu’ils ont quitté
l’appareil, mais pas le carnet sur l’appareil lui-même. Le fichier `friendbutlr-sync.json`
décrit plus bas n’est pas chiffré avec ce mot de passe ; il a le sien
(Chiffrer le fichier de synchronisation, plus bas). Définir un mot de passe
remplace les sauvegardes automatiques non protégées que FriendButlr avait enregistrées auparavant par une
sauvegarde protégée ; les sauvegardes que vous aviez exportées auparavant restent telles quelles.

## Téléphone et ordinateur

Pour avoir le même carnet sur deux appareils, FriendButlr écrit un fichier appelé
`friendbutlr-sync.json`, au format de sauvegarde, et fusionne la copie écrite
par votre autre appareil. Il n’est pas chiffré, sauf si vous activez Chiffrer le
fichier de synchronisation (plus bas). FriendButlr n’envoie ce fichier nulle part et
ne se connecte à rien. Il n’arrive sur l’autre appareil que si vous le gardez
dans un dossier synchronisé par votre propre espace de stockage en ligne (OneDrive, Google Drive, Dropbox),
et ce service en conserve alors une copie selon ses conditions, pas celles de FriendButlr.

- **App Windows, et Chrome ou Edge sur un ordinateur** : vous choisissez un dossier.
  FriendButlr ne lit et n’écrit que les fichiers nommés `friendbutlr-sync` suivi de `.json`
  dans ce dossier, et seulement quand vous appuyez sur Synchroniser avec le dossier. Il retient
  le dossier que vous avez choisi, sur cet appareil.
- **App Android** : FriendButlr écrit le fichier dans l’espace de stockage privé de l’app et
  le transmet à la feuille de partage d’Android. Vous choisissez l’application qui le reçoit. Pour
  lire un fichier, vous le choisissez dans le sélecteur de fichiers d’Android.

Le fichier garde aussi la trace de ce que vous avez supprimé (quel élément, et quand, pas son
contenu) pendant 365 jours, pour que l’autre appareil puisse le supprimer aussi.

**Chiffrer le fichier de synchronisation** (facultatif, désactivé par défaut) : avec un mot de passe
que vous choisissez, le fichier de synchronisation est chiffré sur l’appareil avant d’être écrit ou envoyé
(PBKDF2-HMAC-SHA-256 et AES-256-GCM, comme pour les sauvegardes protégées) : votre
espace de stockage en ligne, et toute personne qui peut ouvrir le dossier, ne détient donc que le fichier
chiffré. Chaque appareil qui synchronise a besoin du même mot de passe. Le mot de passe n’est pas
enregistré et ne peut pas être récupéré ; chaque appareil conserve la clé tirée de celui-ci (dans
l’espace de stockage propre de l’app sur cet appareil, pas dans les sauvegardes ni dans le fichier de
synchronisation) pour pouvoir synchroniser sans le demander à chaque fois. Un appareil qui n’a pas le mot
de passe, ou à qui l’on donne un mauvais mot de passe, ne lit pas le fichier, ne le fusionne pas et ne
l’écrase pas. Un appareil qui chiffre demande avant de fusionner un fichier de synchronisation qui n’est
pas chiffré, puisque toute personne qui peut écrire dans le dossier aurait pu en déposer un ; si vous
choisissez Laisser tel quel, rien n’est fusionné depuis ce fichier. Comme le mot de passe de
sauvegarde, cela protège le fichier une fois qu’il a quitté l’appareil, pas le carnet sur l’appareil
lui-même.

### Assistants IA

Le code source comprend un programme facultatif, le serveur MCP de FriendButlr
(`mcp/`), que vous pouvez lancer sur votre propre ordinateur pour permettre à un assistant IA (Claude
Desktop, Claude Code ou un autre qui parle le Model Context Protocol) de lire
le dossier de synchronisation et, sauf si vous le lancez en lecture seule, d’y ajouter des fichiers. Il ne
fait pas partie de l’app et rien ne le lance si vous ne le configurez pas. Si vous le faites,
tout ce que l’assistant lit par son intermédiaire, ce qui peut être n’importe quoi dans votre
carnet, est envoyé à l’entreprise qui fait fonctionner l’assistant, selon les conditions de cette
entreprise, pas celles de FriendButlr. Les modifications qu’il fait sont enregistrées dans des fichiers
supplémentaires nommés `friendbutlr-sync-ai-` suivi d’une heure et de `.json`,
que l’app fusionne puis supprime lors de sa synchronisation suivante. Ils sont chiffrés quand le fichier
de synchronisation l’est, avec le mot de passe que vous donnez au serveur. Il n’écrit
jamais `friendbutlr-sync.json` et ne modifie ni ne supprime jamais un fichier qu’il n’a pas créé.

## Sauvegarde système d’Android

Android peut sauvegarder les données des applications sur votre compte Google et les copier sur un nouveau
téléphone, si vous avez activé cette option dans les paramètres du téléphone. L’app Android de FriendButlr
ne s’en exclut pas : votre carnet peut donc y être inclus. Cette copie est
faite par Android selon les conditions de Google, pas par FriendButlr. Qu’Android inclue
réellement le carnet n’a pas été testé sur un téléphone.

## Supprimer vos données

Supprimer une personne dans FriendButlr supprime avec elle ses dates, notes, recommandations,
infos épinglées, étiquettes et liens avec d’autres personnes, et la retire des
rendez-vous prévus et des rappels pour en organiser un (un rendez-vous ou rappel qui ne concerne plus personne est
supprimé). Supprimer une étiquette
la retire de tout le monde et ne supprime personne.

Pour tout retirer, utilisez **Paramètres, Tout effacer sur cet appareil** (saisissez
EFFACER pour confirmer). « Code PIN oublié ? » sur l’écran de verrouillage fait la même chose. Cela supprime,
sur cet appareil :

- les deux bases de données de FriendButlr (le carnet, et l’état des sauvegardes avec l’éventuelle
  clé du mot de passe de sauvegarde et celle du fichier de synchronisation), supprimées plutôt que vidées ;
- chaque réglage que FriendButlr garde dans l’espace de stockage local de l’app, y compris le
  verrouillage de l’app et le code PIN, les réglages des rappels et du widget, l’ordre de tri, l’ouverture ou non des
  filtres de Personnes, la langue et la taille du texte ;
- les rappels programmés sur Android, et les rappels déjà affichés ;
- les lignes enregistrées du widget Android, qui affiche alors « ouvrez l’app » ;
- le dossier de sauvegarde automatique et le dossier de synchronisation qu’il a retenus : sur Android,
  l’autorisation d’accès au dossier de sauvegarde est abandonnée, et l’app Windows oublie
  les deux chemins ; le dossier de synchronisation d’un navigateur disparaît avec la base de données ;
- les fichiers restés dans le cache de l’app Android après le partage d’un export ou d’une sauvegarde ;
- l’option « Démarrer FriendButlr à la connexion » de l’app Windows, qui est désactivée.

L’app redémarre ensuite comme si elle venait d’être installée. Elle ne peut pas supprimer :

- les fichiers de sauvegarde que vous avez exportés ou enregistrés, ni les fichiers d’un dossier de sauvegarde
  automatique ou le fichier de synchronisation dans votre espace de stockage en ligne : supprimez-les là où ils se trouvent ;
- une copie dans la sauvegarde propre à Android sur votre compte Google (voir plus haut) ;
- ce que conserve le système plutôt que FriendButlr : l’autorisation d’afficher des
  notifications, un pack de langue pour la reconnaissance vocale qu’Android a téléchargé pour la
  dictée, et un identifiant Windows Hello ou une clé d’accès créés pour le verrouillage de l’app.

Désinstaller l’app supprime aussi les données de FriendButlr sur Android, tout comme effacer les données
du site dans un navigateur. Désinstaller l’app Windows conserve vos données pour
qu’une mise à niveau ne les perde pas ; elles se trouvent dans le dossier `%APPDATA%\FriendButlr`.

## Si le développement s’arrête

Votre carnet continuerait de fonctionner. Les apps Android et Windows fonctionnent sans
aucun serveur. Une copie installée depuis un navigateur continue de s’ouvrir hors ligne tant
que le navigateur garde ses fichiers : exportez donc une sauvegarde si vous en dépendez.

Vous pouvez tout exporter à tout moment, sans compte ni serveur. La sauvegarde est un
simple fichier JSON dont le format est décrit dans
[le format du fichier de sauvegarde](../backup-format/) : il peut donc être lu sans FriendButlr.

## Modifications de cette politique

Cette politique est mise à jour en même temps que tout changement de ce que FriendButlr
enregistre, des autorisations qu’il demande ou de ce qui quitte l’appareil. Ces
changements sont listés dans les Nouveautés.

## Contact

Pour toute question sur cette politique ou sur vos données : ouvrez un ticket (« issue ») sur
[github.com/leonarduk/FriendButlr/issues](https://github.com/leonarduk/FriendButlr/issues).
Les tickets sont publics : merci de ne pas y indiquer d’informations personnelles. FriendButlr
ne détient aucune donnée vous concernant à consulter, corriger ou supprimer : tout se trouve sur votre
propre appareil, sous votre contrôle.
