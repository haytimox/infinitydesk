# InfinityDesk — Privacy policy / Politique de confidentialité

*English below. Version française plus bas.*

InfinityDesk is the remote support app of **Infinity Solutions** (Casablanca, Morocco). This page lists every
piece of information the app sends over the network, where it goes, and why. It applies to the builds published
from this repository.

## Where InfinityDesk connects

InfinityDesk talks only to servers run by Infinity Solutions. Their addresses are built into the app and cannot
be changed by the user:

| Server | What it receives | Why |
|---|---|---|
| **InfinityDesk ID / relay server** (`infinitydesk.app.infinity.ma`) | The computer's InfinityDesk ID and public key, its public IP address and NAT type. During a session that cannot connect directly, the session traffic passes through this server; it is end-to-end encrypted between the two computers and the server cannot read it. | To let a technician find and reach the computer. |
| **Infinity Field Service** (`it.app.infinity.ma`), Infinity Solutions' support console | Every 15 seconds while InfinityDesk runs (every 3 seconds during a session): the InfinityDesk ID, an identifier of the computer derived from the Windows machine ID, the app version and the open sessions. Once, and again when it changes: the computer name, the Windows user name, the operating system, the processor and the amount of memory. For each session: who connected (InfinityDesk ID, name and IP address), when, the session type and when it ended; for file transfers, the folder and the names and sizes of the files (the 10 largest); security alerts such as repeated wrong passwords. If a technician signs in: their login and address book. | To show the computer in the support console and keep a record of each intervention. |

InfinityDesk does **not** send anything to RustDesk's servers or to any other third party, has no advertising
or analytics, and does not check for RustDesk updates. Links to outside websites (for example
"Powered by RustDesk") only open when you click them.

## Your control

- When you run InfinityDesk without installing it, nothing is sent once you close its window.
- When it is installed, it runs as a Windows service until you stop it or uninstall it (Windows Settings →
  Apps → InfinityDesk → Uninstall).
- Nobody can see or control your computer unless they have its ID and its password, or you accept the
  connection.

Infinity Solutions uses this information only to provide support and keep the history of its interventions,
and does not sell or share it. To ask what is kept about you, or to have it deleted, contact Infinity
Solutions through your usual support contact.

---

# Politique de confidentialité (français)

InfinityDesk est l'application d'assistance à distance d'**Infinity Solutions** (Casablanca, Maroc). Cette page
indique toutes les informations que l'application envoie sur le réseau, à qui, et pourquoi. Elle s'applique aux
versions publiées depuis ce dépôt.

## À quoi InfinityDesk se connecte

InfinityDesk ne communique qu'avec des serveurs exploités par Infinity Solutions. Leurs adresses sont intégrées
à l'application et l'utilisateur ne peut pas les changer :

| Serveur | Ce qu'il reçoit | Pourquoi |
|---|---|---|
| **Serveur d'identification et de relais InfinityDesk** (`infinitydesk.app.infinity.ma`) | L'ID InfinityDesk de l'ordinateur et sa clé publique, son adresse IP publique et son type de NAT. Lors d'une session qui ne peut pas se connecter directement, le trafic passe par ce serveur ; il est chiffré de bout en bout entre les deux ordinateurs et le serveur ne peut pas le lire. | Permettre au technicien de trouver et de joindre l'ordinateur. |
| **Infinity Field Service** (`it.app.infinity.ma`), la console d'assistance d'Infinity Solutions | Toutes les 15 secondes tant qu'InfinityDesk fonctionne (toutes les 3 secondes pendant une session) : l'ID InfinityDesk, un identifiant de l'ordinateur dérivé de l'identifiant machine de Windows, la version de l'application et les sessions ouvertes. Une fois, puis à chaque changement : le nom de l'ordinateur, le nom de l'utilisateur Windows, le système d'exploitation, le processeur et la quantité de mémoire. Pour chaque session : qui s'est connecté (ID et nom InfinityDesk, adresse IP), quand, le type de session et sa fin ; pour les transferts de fichiers, le dossier, ainsi que le nom et la taille des fichiers (les 10 plus gros) ; les alertes de sécurité, par exemple des mots de passe erronés répétés. Si un technicien se connecte à son compte : son identifiant et son carnet d'adresses. | Afficher l'ordinateur dans la console d'assistance et garder la trace de chaque intervention. |

InfinityDesk n'envoie **rien** aux serveurs de RustDesk ni à aucun autre tiers, ne contient ni publicité ni
mesure d'audience, et ne recherche pas de mises à jour RustDesk. Les liens vers des sites extérieurs (par exemple
« Powered by RustDesk ») ne s'ouvrent que si vous cliquez dessus.

## Ce que vous contrôlez

- Si vous lancez InfinityDesk sans l'installer, plus rien n'est envoyé dès que vous fermez sa fenêtre.
- Une fois installé, il fonctionne comme service Windows jusqu'à ce que vous l'arrêtiez ou le désinstalliez
  (Paramètres Windows → Applications → InfinityDesk → Désinstaller).
- Personne ne peut voir ni contrôler votre ordinateur sans son ID et son mot de passe, ou sans que vous
  acceptiez la connexion.

Infinity Solutions n'utilise ces informations que pour assurer l'assistance et garder l'historique de ses
interventions, et ne les vend ni ne les partage. Pour savoir ce qui est conservé à votre sujet, ou le faire
supprimer, contactez Infinity Solutions par votre contact d'assistance habituel.
