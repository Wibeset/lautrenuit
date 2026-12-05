"""Every word of lautrenuit.app, in English, French and Spanish. build.py turns it into pages.

French is written with plain spaces: build.py adds the no-break spaces before ? ! : ; » and after «.
L’autre nuit is « une app »: in French it takes the feminine (« elle montre ce qui revient »).
Only describe what the app does (../lautrenuit-ios/README.md): it never interprets dreams and gives no health advice.
"""

# ------------------------------------------------------------------ Shared words
L10N = {
    "en": dict(skip="Skip to content", support="Support", privacy="Privacy", guides="Guides", footer="Footer",
               crumbs="Breadcrumb", aside="L’autre nuit on iPhone", love="love",
               made='Made with {heart} by <a href="https://wibeset.ca">Wibeset</a>. Developed in Canada.',
               cta="L’autre nuit is coming soon to the App Store, for iPhone: free, with no account, no ads and no subscription.",
               related="Related guides", questions="Questions",
               q='See the <a href="{home}#faq-heading">frequently asked questions</a> or visit <a href="{support}">Support</a>.',
               updated="Last updated: November 28, 2026"),
    "fr": dict(skip="Aller au contenu", support="Assistance", privacy="Confidentialité", guides="Guides", footer="Pied de page",
               crumbs="Fil d’Ariane", aside="L’autre nuit sur iPhone", love="amour",
               made='Fait avec {heart} par <a href="https://wibeset.ca">Wibeset</a>. Développé au Canada.',
               cta="L’autre nuit arrive bientôt sur l’App Store, pour iPhone : gratuite, sans compte, sans pub et sans abonnement.",
               related="Guides liés", questions="Questions",
               q='Consulte les <a href="{home}#faq-heading">questions fréquentes</a> ou l’<a href="{support}">assistance</a>.',
               updated="Dernière mise à jour : 28 novembre 2026"),
    "es": dict(skip="Saltar al contenido", support="Soporte", privacy="Privacidad", guides="Guías", footer="Pie de página",
               crumbs="Ruta de navegación", aside="L’autre nuit en iPhone", love="amor",
               made='Hecho con {heart} por <a href="https://wibeset.ca">Wibeset</a>. Desarrollado en Canadá.',
               cta="L’autre nuit llega pronto a la App Store, para iPhone: gratis, sin cuenta, sin anuncios y sin suscripción.",
               related="Guías relacionadas", questions="Preguntas",
               q='Consulta las <a href="{home}#faq-heading">preguntas frecuentes</a> o visita el <a href="{support}">soporte</a>.',
               updated="Última actualización: 28 de noviembre de 2026"),
}

# ------------------------------------------------------------------ Home pages
# The five screens of the phone on the right, captured by scripts/capture-screens.sh, in this order.
SCREENS = ("nights", "capture", "dream", "elements", "sky")

HOME = {
    "en": dict(
        title="L’autre nuit — A dream journal for iPhone",
        desc="Catch your dreams before they fade: a dictation in the dark, on your iPhone, and back to sleep. A free dream journal with no account, no ads and Face ID.",
        label="L’autre nuit — Dream journal for iPhone",
        h1='Catch your dreams <em class="swash">before they fade</em>.',
        intro="Ten seconds on waking, in the dark: you tell your dream, your iPhone writes it down, and you go back to sleep. Over time, L’autre nuit shows you what comes back. Free, with no account, no ads and no subscription.",
        store="Coming soon to the App Store", platform="iPhone, in English, French and Spanish",
        screens=[
            ("nights", "Your nights, one after another.", "Every dream on the night it was dreamt, with your recall rate over the last thirty nights. A fragment counts, and so does a morning when nothing stayed with you."),
            ("capture", "Ten seconds, in the dark.", "One gesture from Control Center, the Lock Screen or the Action button, or “Hey Siri, note a dream”. The screen stays black and dim red so it won’t dazzle you, dictation writes your dream as you speak, on your iPhone, and it saves itself if you fall back asleep."),
            ("dream", "Read it and complete it later.", "Add a title, the people, places, themes and emotions, whether it was lucid or a nightmare, how vivid it was. On iPhones with Apple Intelligence, L’autre nuit suggests a title and the elements named in your story, to accept one by one, offline."),
            ("elements", "What comes back.", "The childhood home, the forgotten exam, water: L’autre nuit gathers the people, places and themes that return from one dream to the next. It doesn’t interpret anything: it shows what comes back, the meaning is yours."),
            ("sky", "Your sky.", "Your recall rate, lucid dreams, nightmares, emotions over time and your sleep from Apple Health. Streaks that forgive one night a week, fifteen levels from Sleeper to Oneironaut, eighteen milestones and your year in review."),
        ],
        alts={
            "nights": "Nights: the ring of the last thirty nights and the latest dreams",
            "capture": "The capture screen, black and dim red, writing a dream as it is told",
            "dream": "A dream’s page: its story, its people, places, themes and emotions, and how vivid it was",
            "elements": "A place that comes back, the childhood home: its dreams month by month and what comes with it",
            "sky": "Sky: the recall rate and the figures of the nights followed",
        },
        features_h="All the features.",
        features=[
            "Ten-second capture: Control Center, Lock Screen, Action button and Siri",
            "Made for the dark: Black and dim red, no flash, saved even if you fall asleep",
            "On-device dictation: Your voice never leaves your iPhone",
            "Elements: People, places, themes and emotions that come back",
            "Lucid dreams and nightmares: Marked, counted and followed over time",
            "Intentions and reality checks: An intention for the night, gentle reminders by day",
            "Sky: Recall rate, emotions, sleep from Apple Health, levels and milestones",
            "Face ID: Your journal locked by default",
            "iCloud sync: Your dreams in your private iCloud",
            "Yours to keep: Backup, Markdown, PDF and CSV export",
        ],
        faq_h="Frequently asked questions.",
        faq=[
            ("Is L’autre nuit free?", "Yes. L’autre nuit is free, with no ads, no subscription and no account."),
            ("How do I note a dream half-asleep?", "Add the “Note a dream” control to Control Center, the Lock Screen or the Action button, or say “Hey Siri, note a dream”. The capture screen opens already listening: tell your dream, then stop, or simply fall back asleep, it saves itself after a silence. The first time you open the app in the morning, it opens on the capture too."),
            ("Is my voice sent anywhere?", "No. Dictation runs on your iPhone only. If your language’s dictation isn’t available on the device yet, L’autre nuit keeps the recording until it can transcribe it on the iPhone. Each time, you choose whether to keep the audio with the dream."),
            ("Does L’autre nuit interpret my dreams?", "No. There’s no dream dictionary and no symbolism. L’autre nuit shows the people, places and themes that come back; the meaning is yours."),
            ("Who can read my dreams?", "Only you. Your journal is protected by Face ID by default, the capture screen never shows earlier dreams, and your dreams stay on your iPhone and, if you like, in your private iCloud, which we can’t access."),
            ("What does Apple Intelligence do?", "On iPhones that support it, it suggests a title, punctuation and the people, places and themes named in your story, to accept one by one. It runs on the device, offline. Without it, everything else works the same."),
            ("Does L’autre nuit help with lucid dreaming?", "It gives you the tools many lucid dreamers use: a journal to spot what comes back, an intention to set before sleep, and reality-check reminders during the day. You can mark a dream as lucid and follow how often it happens."),
            ("What does L’autre nuit read from Health?", "Only your sleep, if you allow it, to show it next to your dreams. L’autre nuit never writes to Health."),
            ("Can I get my dreams out?", "Yes. A backup file to restore on another iPhone, and exports in Markdown, PDF and CSV."),
            ("Is L’autre nuit on Android?", "No. L’autre nuit is coming soon to iPhone, in English, French and Spanish."),
        ],
        more='More questions? <a href="support/">Visit Support</a>.',
        like="You may also like.", soon="(coming soon)",
        apps=[("https://coutume.app/", "Coutume", "Keep your habits, one day at a time", False),
              ("https://reliure.me/", "Reliure", "Your reading life, bound together", False),
              ("https://arpente.app/", "Arpente", "Every step tells a story", False),
              ("https://porcom.app/", "Porcom", "A tiny journal for everything you watch", False),
              ("https://dernierverre.app/", "Dernier Verre", "One more, perfectly mixed", False)],
        makers="From the same makers.",
        web=[("https://puuun.ch/", "Puuunch", "Time tracking and timesheets for small teams."),
             ("https://makearesu.me/", "Make a resume", "Make a resume in 5 minutes")],
    ),
    "fr": dict(
        title="L’autre nuit — Journal de rêves pour iPhone",
        desc="Garde tes rêves avant qu’ils s’effacent : une dictée dans le noir, sur ton iPhone, et tu te rendors. Un journal de rêves gratuit, sans compte, sans pub, avec Face ID.",
        label="L’autre nuit — Journal de rêves pour iPhone",
        h1='Garde tes rêves <em class="swash">avant qu’ils s’effacent</em>.',
        intro="Dix secondes au réveil, dans le noir : tu racontes ton rêve, ton iPhone l’écrit, et tu te rendors. Avec le temps, L’autre nuit te montre ce qui revient. Gratuite, sans compte, sans pub et sans abonnement.",
        store="Bientôt sur l’App Store", platform="iPhone, en français, en anglais et en espagnol",
        screens=[
            ("nights", "Tes nuits, l’une après l’autre.", "Chaque rêve sur la nuit où tu l’as fait, avec ton taux de souvenir des trente dernières nuits. Un fragment compte, et un matin où rien ne t’est resté aussi."),
            ("capture", "Dix secondes, dans le noir.", "Un geste depuis le Centre de contrôle, l’écran verrouillé ou le bouton Action, ou « Dis Siri, noter un rêve ». L’écran reste noir et rouge sombre pour ne pas t’éblouir, la dictée écrit ton rêve en direct, sur l’iPhone, et il se garde seul si tu te rendors."),
            ("dream", "Relis et complète plus tard.", "Donne un titre, note les personnes, les lieux, les thèmes et les émotions, si c’était un rêve lucide ou un cauchemar, à quel point il était net. Sur les iPhone avec Apple Intelligence, L’autre nuit propose un titre et les éléments nommés dans ton récit, à accepter un par un, sans réseau."),
            ("elements", "Ce qui revient.", "La maison d’enfance, l’examen oublié, l’eau : L’autre nuit rassemble les personnes, les lieux et les thèmes qui reviennent d’un rêve à l’autre. Elle n’interprète rien : elle montre ce qui revient, le sens t’appartient."),
            ("sky", "Ton ciel.", "Ton taux de souvenir, tes rêves lucides, tes cauchemars, tes émotions dans le temps et ton sommeil lu dans Santé. Des séquences qui pardonnent une nuit par semaine, quinze niveaux de Dormeur à Onironaute, dix-huit jalons et ton bilan de l’année."),
        ],
        alts={
            "nights": "Nuits : l’anneau des trente dernières nuits et les derniers rêves",
            "capture": "L’écran de capture, noir et rouge sombre, qui écrit un rêve pendant qu’on le raconte",
            "dream": "La page d’un rêve : son récit, ses personnes, lieux, thèmes et émotions, et sa netteté",
            "elements": "Un lieu qui revient, la maison d’enfance : ses rêves mois par mois et ce qui l’accompagne",
            "sky": "Ciel : le taux de souvenir et les chiffres des nuits suivies",
        },
        features_h="Toutes les fonctionnalités.",
        features=[
            "Capture en dix secondes: Centre de contrôle, écran verrouillé, bouton Action et Siri",
            "Faite pour le noir: Noir et rouge sombre, sans éclat, gardée même si tu te rendors",
            "Dictée sur l’appareil: Ta voix ne quitte jamais ton iPhone",
            "Éléments: Les personnes, les lieux, les thèmes et les émotions qui reviennent",
            "Rêves lucides et cauchemars: Notés, comptés et suivis dans le temps",
            "Intentions et tests de réalité: Une intention pour la nuit, de petits rappels le jour",
            "Ciel: Taux de souvenir, émotions, sommeil lu dans Santé, niveaux et jalons",
            "Face ID: Ton journal verrouillé par défaut",
            "Synchro iCloud: Tes rêves dans ton iCloud privé",
            "À toi pour de bon: Sauvegarde, export Markdown, PDF et CSV",
        ],
        faq_h="Questions fréquentes.",
        faq=[
            ("L’autre nuit est-elle gratuite ?", "Oui. L’autre nuit est gratuite, sans pub, sans abonnement et sans compte."),
            ("Comment noter un rêve à moitié endormi ?", "Ajoute la commande « Noter un rêve » au Centre de contrôle, à l’écran verrouillé ou au bouton Action, ou dis « Dis Siri, noter un rêve ». L’écran de capture s’ouvre déjà à l’écoute : raconte ton rêve, puis arrête, ou rendors-toi simplement, il se garde seul après un silence. La première fois que tu ouvres l’app le matin, elle s’ouvre aussi sur la capture."),
            ("Ma voix est-elle envoyée quelque part ?", "Non. La dictée se fait sur ton iPhone seulement. Si la dictée de ta langue n’est pas encore disponible sur l’appareil, L’autre nuit garde l’enregistrement jusqu’à pouvoir le transcrire sur l’iPhone. À chaque rêve, tu choisis de garder l’audio ou non."),
            ("L’autre nuit interprète-t-elle mes rêves ?", "Non. Pas de dictionnaire des rêves, pas de symbolique. L’autre nuit montre les personnes, les lieux et les thèmes qui reviennent ; le sens t’appartient."),
            ("Qui peut lire mes rêves ?", "Toi seulement. Ton journal est protégé par Face ID par défaut, l’écran de capture ne montre jamais les rêves précédents, et tes rêves restent sur ton iPhone et, si tu veux, dans ton iCloud privé, auquel nous n’avons pas accès."),
            ("Que fait Apple Intelligence ?", "Sur les iPhone compatibles, elle propose un titre, la ponctuation et les personnes, les lieux et les thèmes nommés dans ton récit, à accepter un par un. Tout se fait sur l’appareil, sans réseau. Sans elle, tout le reste fonctionne pareil."),
            ("L’autre nuit aide-t-elle à faire des rêves lucides ?", "Elle te donne les outils qu’utilisent beaucoup de rêveurs lucides : un journal pour repérer ce qui revient, une intention à poser avant de dormir et des rappels de tests de réalité pendant la journée. Tu peux marquer un rêve comme lucide et suivre combien de fois ça arrive."),
            ("Que lit L’autre nuit dans Santé ?", "Seulement ton sommeil, si tu le permets, pour le montrer à côté de tes rêves. L’autre nuit n’écrit jamais dans Santé."),
            ("Puis-je récupérer mes rêves ?", "Oui. Un fichier de sauvegarde à restaurer sur un autre iPhone, et des exports Markdown, PDF et CSV."),
            ("L’autre nuit est-elle sur Android ?", "Non. L’autre nuit arrive bientôt sur iPhone, en français, en anglais et en espagnol."),
        ],
        more='D’autres questions ? <a href="assistance/">Visite l’assistance</a>.',
        like="Tu aimeras aussi.", soon="(bientôt)",
        apps=[("https://coutume.app/fr/", "Coutume", "Tiens tes habitudes, un jour à la fois", False),
              ("https://reliure.me/fr/", "Reliure", "Toutes tes lectures, reliées", False),
              ("https://arpente.app/fr/", "Arpente", "Chaque pas raconte un parcours", False),
              ("https://porcom.app/fr/", "Porcom", "Un petit journal pour tout ce que tu regardes", False),
              ("https://dernierverre.app/fr/", "Dernier Verre", "Un dernier, parfaitement dosé", False)],
        makers="Des mêmes créateurs.",
        web=[("https://puuun.ch/", "Puuunch", "Suivi du temps et feuilles de temps pour petites équipes."),
             ("https://makearesu.me/", "Make a resume", "Crée un CV en 5 minutes")],
    ),
    "es": dict(
        title="L’autre nuit — Diario de sueños para iPhone",
        desc="Guarda tus sueños antes de que se borren: un dictado a oscuras, en tu iPhone, y a dormir. Un diario de sueños gratis, sin cuenta, sin anuncios y con Face ID.",
        label="L’autre nuit — Diario de sueños para iPhone",
        h1='Guarda tus sueños <em class="swash">antes de que se borren</em>.',
        intro="Diez segundos al despertar, a oscuras: cuentas tu sueño, tu iPhone lo escribe y vuelves a dormir. Con el tiempo, L’autre nuit te muestra lo que vuelve. Gratis, sin cuenta, sin anuncios y sin suscripción.",
        store="Próximamente en la App Store", platform="iPhone, en español, inglés y francés",
        screens=[
            ("nights", "Tus noches, una tras otra.", "Cada sueño en la noche en que lo soñaste, con tu tasa de recuerdo de las últimas treinta noches. Un fragmento cuenta, y una mañana en que no te quedó nada también."),
            ("capture", "Diez segundos, a oscuras.", "Un gesto desde el Centro de control, la pantalla bloqueada o el botón de Acción, u “Oye Siri, anotar un sueño”. La pantalla se queda negra y rojo tenue para no deslumbrarte, el dictado escribe tu sueño mientras hablas, en el iPhone, y se guarda solo si vuelves a dormirte."),
            ("dream", "Reléelo y complétalo después.", "Ponle un título, anota las personas, los lugares, los temas y las emociones, si fue un sueño lúcido o una pesadilla, qué tan nítido fue. En los iPhone con Apple Intelligence, L’autre nuit sugiere un título y los elementos nombrados en tu relato, para aceptar uno por uno, sin conexión."),
            ("elements", "Lo que vuelve.", "La casa de la infancia, el examen olvidado, el agua: L’autre nuit reúne las personas, los lugares y los temas que regresan de un sueño a otro. No interpreta nada: muestra lo que vuelve, el sentido es tuyo."),
            ("sky", "Tu cielo.", "Tu tasa de recuerdo, tus sueños lúcidos, tus pesadillas, tus emociones en el tiempo y tu sueño leído en Salud. Rachas que perdonan una noche por semana, quince niveles de Durmiente a Onironauta, dieciocho logros y tu resumen del año."),
        ],
        alts={
            "nights": "Noches: el anillo de las últimas treinta noches y los últimos sueños",
            "capture": "La pantalla de captura, negra y rojo tenue, que escribe un sueño mientras se cuenta",
            "dream": "La página de un sueño: su relato, sus personas, lugares, temas y emociones, y su nitidez",
            "elements": "Un lugar que vuelve, la casa de la infancia: sus sueños mes a mes y lo que lo acompaña",
            "sky": "Cielo: la tasa de recuerdo y las cifras de las noches seguidas",
        },
        features_h="Todas las funciones.",
        features=[
            "Captura en diez segundos: Centro de control, pantalla bloqueada, botón de Acción y Siri",
            "Hecha para la oscuridad: Negro y rojo tenue, sin destellos, guardada aunque te duermas",
            "Dictado en el dispositivo: Tu voz nunca sale de tu iPhone",
            "Elementos: Las personas, los lugares, los temas y las emociones que vuelven",
            "Sueños lúcidos y pesadillas: Marcados, contados y seguidos en el tiempo",
            "Intenciones y pruebas de realidad: Una intención para la noche, recordatorios suaves de día",
            "Cielo: Tasa de recuerdo, emociones, sueño de Salud, niveles y logros",
            "Face ID: Tu diario bloqueado por defecto",
            "Sincronización con iCloud: Tus sueños en tu iCloud privado",
            "Tuyos para siempre: Respaldo, exportación en Markdown, PDF y CSV",
        ],
        faq_h="Preguntas frecuentes.",
        faq=[
            ("¿L’autre nuit es gratis?", "Sí. L’autre nuit es gratis, sin anuncios, sin suscripción y sin cuenta."),
            ("¿Cómo anoto un sueño medio dormido?", "Añade el control “Anotar un sueño” al Centro de control, a la pantalla bloqueada o al botón de Acción, o di “Oye Siri, anotar un sueño”. La pantalla de captura se abre ya escuchando: cuenta tu sueño y detente, o simplemente vuelve a dormirte, se guarda solo tras un silencio. La primera vez que abres la app por la mañana, también se abre en la captura."),
            ("¿Mi voz se envía a algún lado?", "No. El dictado se hace solo en tu iPhone. Si el dictado de tu idioma aún no está disponible en el dispositivo, L’autre nuit guarda la grabación hasta poder transcribirla en el iPhone. En cada sueño, eliges si guardas el audio o no."),
            ("¿L’autre nuit interpreta mis sueños?", "No. No hay diccionario de sueños ni simbología. L’autre nuit muestra las personas, los lugares y los temas que vuelven; el sentido es tuyo."),
            ("¿Quién puede leer mis sueños?", "Solo tú. Tu diario está protegido con Face ID por defecto, la pantalla de captura nunca muestra sueños anteriores, y tus sueños se quedan en tu iPhone y, si quieres, en tu iCloud privado, al que no tenemos acceso."),
            ("¿Qué hace Apple Intelligence?", "En los iPhone compatibles, sugiere un título, la puntuación y las personas, los lugares y los temas nombrados en tu relato, para aceptar uno por uno. Todo se hace en el dispositivo, sin conexión. Sin ella, todo lo demás funciona igual."),
            ("¿L’autre nuit ayuda a tener sueños lúcidos?", "Te da las herramientas que usan muchos soñadores lúcidos: un diario para detectar lo que vuelve, una intención para antes de dormir y recordatorios de pruebas de realidad durante el día. Puedes marcar un sueño como lúcido y seguir cuántas veces pasa."),
            ("¿Qué lee L’autre nuit de Salud?", "Solo tu sueño, si lo permites, para mostrarlo junto a tus sueños. L’autre nuit nunca escribe en Salud."),
            ("¿Puedo sacar mis sueños?", "Sí. Un archivo de respaldo para restaurar en otro iPhone, y exportaciones en Markdown, PDF y CSV."),
            ("¿L’autre nuit está en Android?", "No. L’autre nuit llega pronto a iPhone, en español, inglés y francés."),
        ],
        more='¿Más preguntas? <a href="soporte/">Visita el soporte</a>.',
        like="También te puede gustar.", soon="(próximamente)",
        apps=[("https://coutume.app/es/", "Coutume", "Mantén tus hábitos, un día a la vez", False),
              ("https://reliure.me/", "Reliure", "Tu vida lectora, encuadernada", False),
              ("https://arpente.app/", "Arpente", "Cada paso cuenta una historia", False),
              ("https://porcom.app/", "Porcom", "Un pequeño diario de todo lo que ves", False),
              ("https://dernierverre.app/", "Dernier Verre", "Uno más, perfectamente mezclado", False)],
        makers="De los mismos creadores.",
        web=[("https://puuun.ch/", "Puuunch", "Control de tiempo y hojas de horas para equipos pequeños."),
             ("https://makearesu.me/", "Make a resume", "Crea un currículum en 5 minutos")],
    ),
}

# ------------------------------------------------------------------ Support
SUPPORT = {
    "en": dict(
        title="Support — L’autre nuit",
        desc="Help and contact for L’autre nuit: the capture control, dictation, Face ID, audio, iCloud, backups and exports.",
        h1="Support",
        lede="A question, a dream that didn’t save or an idea for L’autre nuit? Write to us, we read every message.",
        contact='<h2>Contact us</h2>\n      <p>Write to us at <a href="mailto:hello@wibeset.ca?subject=L%E2%80%99autre%20nuit">hello@wibeset.ca</a>. We usually reply within two business days, in English or French. For a problem, tell us your iPhone model and iOS version, and attach a screenshot if you can. Please don’t send us your dreams: we don’t need them to help.</p>',
        faq_h="Frequently asked questions",
        faq=[
            ("How do I add the “Note a dream” control?", "Open Control Center, touch and hold an empty spot, tap <strong>Add a Control</strong> and choose L’autre nuit. On the Lock Screen, touch and hold it, tap <strong>Customize</strong>, then replace one of the two buttons at the bottom. On an iPhone with an Action button, go to Settings › Action Button › Controls."),
            ("Dictation doesn’t write anything", "L’autre nuit needs the microphone and speech recognition: go to Settings › L’autre nuit and turn them on. If your language’s dictation isn’t on the iPhone yet, the dream is recorded and transcribed later, on the device; you’ll see it in “To complete” on Nights."),
            ("The capture stopped on its own", "That’s on purpose: after a silence (20 seconds once you’ve spoken, a minute if nothing was said), L’autre nuit saves the dream as it is, in case you fell back asleep. Nothing is lost, even a fragment."),
            ("Is the audio of my dream kept?", "Only if you choose. The “Audio” button on the capture screen decides for each dream, starting from the setting in Profile › Privacy (off by default). Without it, the recording is deleted as soon as the dream is written."),
            ("Face ID doesn’t show up", "The lock is in Profile › Privacy. It asks for Face ID (or your passcode) when you open the journal, and again after a minute away. The capture screen opens without it, since it never shows earlier dreams."),
            ("My dreams aren’t on my new iPhone", "Check that iCloud is on for L’autre nuit (Settings › [your name] › iCloud) and that “Keep my dreams on this iPhone only” is off in Profile › Privacy, then leave the app open a moment on Wi-Fi. You can also restore a backup file from Profile › Data."),
            ("How do I export my dreams?", "Go to Profile › Data: a backup file (to restore in L’autre nuit), Markdown, PDF for a range of nights, or CSV for a spreadsheet."),
            ("How do I delete my data?", "Delete a dream from its page, or everything from Profile › Data. Deleting the app erases its data from your iPhone; to erase the iCloud copy too, go to Settings › [your name] › iCloud › Manage Storage."),
            ("Is L’autre nuit free?", "Yes, with no ads, no subscription and no account."),
        ],
        privacy='To learn how L’autre nuit handles your information, read our <a href="{privacy}">privacy policy</a>.',
    ),
    "fr": dict(
        title="Assistance — L’autre nuit",
        desc="Aide et contact pour L’autre nuit : la commande de capture, la dictée, Face ID, l’audio, iCloud, les sauvegardes et les exports.",
        h1="Assistance",
        lede="Une question, un rêve qui ne s’est pas gardé ou une idée pour L’autre nuit ? Écris-nous, on lit chaque message.",
        contact='<h2>Nous écrire</h2>\n      <p>Écris-nous à <a href="mailto:hello@wibeset.ca?subject=L%E2%80%99autre%20nuit">hello@wibeset.ca</a>. On répond d’habitude en deux jours ouvrables, en français ou en anglais. Pour un problème, indique ton modèle d’iPhone et ta version d’iOS, et joins une capture d’écran si tu peux. Ne nous envoie pas tes rêves : on n’en a pas besoin pour t’aider.</p>',
        faq_h="Questions fréquentes",
        faq=[
            ("Comment ajouter la commande « Noter un rêve » ?", "Ouvre le Centre de contrôle, maintiens le doigt sur un espace vide, touche <strong>Ajouter une commande</strong> et choisis L’autre nuit. Sur l’écran verrouillé, maintiens le doigt dessus, touche <strong>Personnaliser</strong>, puis remplace l’un des deux boutons du bas. Sur un iPhone avec bouton Action, va dans Réglages › Bouton Action › Commandes."),
            ("La dictée n’écrit rien", "L’autre nuit a besoin du micro et de la reconnaissance vocale : va dans Réglages › L’autre nuit et active-les. Si la dictée de ta langue n’est pas encore sur l’iPhone, le rêve est enregistré et transcrit plus tard, sur l’appareil ; tu le retrouves dans « À compléter » sur Nuits."),
            ("La capture s’est arrêtée seule", "C’est voulu : après un silence (20 secondes une fois que tu as parlé, une minute si rien n’a été dit), L’autre nuit garde le rêve tel quel, au cas où tu te serais rendormi. Rien n’est perdu, même un fragment."),
            ("L’audio de mon rêve est-il gardé ?", "Seulement si tu le choisis. Le bouton « Audio » de l’écran de capture décide pour chaque rêve, à partir du réglage de Profil › Confidentialité (désactivé par défaut). Sinon, l’enregistrement est supprimé dès que le rêve est écrit."),
            ("Face ID ne s’affiche pas", "Le verrou est dans Profil › Confidentialité. Il demande Face ID (ou ton code) quand tu ouvres le journal, et de nouveau après une minute d’absence. L’écran de capture s’ouvre sans lui, puisqu’il ne montre jamais les rêves précédents."),
            ("Mes rêves ne sont pas sur mon nouvel iPhone", "Vérifie qu’iCloud est activé pour L’autre nuit (Réglages › [ton nom] › iCloud) et que « Garder mes rêves sur cet iPhone seulement » est désactivé dans Profil › Confidentialité, puis laisse l’app ouverte un moment en Wi-Fi. Tu peux aussi restaurer un fichier de sauvegarde depuis Profil › Données."),
            ("Comment exporter mes rêves ?", "Va dans Profil › Données : un fichier de sauvegarde (à restaurer dans L’autre nuit), du Markdown, un PDF pour une période de nuits, ou un CSV pour un tableur."),
            ("Comment supprimer mes données ?", "Supprime un rêve depuis sa page, ou tout depuis Profil › Données. Supprimer l’app efface ses données de ton iPhone ; pour effacer aussi la copie iCloud, va dans Réglages › [ton nom] › iCloud › Gérer le stockage."),
            ("L’autre nuit est-elle gratuite ?", "Oui, sans pub, sans abonnement et sans compte."),
        ],
        privacy='Pour savoir comment L’autre nuit traite tes informations, lis notre <a href="{privacy}">politique de confidentialité</a>.',
    ),
    "es": dict(
        title="Soporte — L’autre nuit",
        desc="Ayuda y contacto para L’autre nuit: el control de captura, el dictado, Face ID, el audio, iCloud, los respaldos y las exportaciones.",
        h1="Soporte",
        lede="¿Una pregunta, un sueño que no se guardó o una idea para L’autre nuit? Escríbenos, leemos cada mensaje.",
        contact='<h2>Escríbenos</h2>\n      <p>Escríbenos a <a href="mailto:hello@wibeset.ca?subject=L%E2%80%99autre%20nuit">hello@wibeset.ca</a>. Solemos responder en dos días hábiles, en inglés o en francés. Si tienes un problema, dinos tu modelo de iPhone y tu versión de iOS, y adjunta una captura de pantalla si puedes. No nos envíes tus sueños: no los necesitamos para ayudarte.</p>',
        faq_h="Preguntas frecuentes",
        faq=[
            ("¿Cómo añado el control “Anotar un sueño”?", "Abre el Centro de control, mantén pulsado un espacio vacío, toca <strong>Añadir un control</strong> y elige L’autre nuit. En la pantalla bloqueada, mantenla pulsada, toca <strong>Personalizar</strong> y reemplaza uno de los dos botones de abajo. En un iPhone con botón de Acción, ve a Configuración › Botón de Acción › Controles."),
            ("El dictado no escribe nada", "L’autre nuit necesita el micrófono y el reconocimiento de voz: ve a Configuración › L’autre nuit y actívalos. Si el dictado de tu idioma aún no está en el iPhone, el sueño se graba y se transcribe después, en el dispositivo; lo verás en “Por completar” en Noches."),
            ("La captura se detuvo sola", "Es a propósito: tras un silencio (20 segundos cuando ya hablaste, un minuto si no se dijo nada), L’autre nuit guarda el sueño tal como está, por si volviste a dormirte. No se pierde nada, ni siquiera un fragmento."),
            ("¿Se guarda el audio de mi sueño?", "Solo si lo eliges. El botón “Audio” de la pantalla de captura decide en cada sueño, a partir del ajuste de Perfil › Privacidad (desactivado por defecto). Si no, la grabación se borra en cuanto el sueño queda escrito."),
            ("Face ID no aparece", "El bloqueo está en Perfil › Privacidad. Pide Face ID (o tu código) al abrir el diario, y de nuevo tras un minuto fuera. La pantalla de captura se abre sin él, porque nunca muestra sueños anteriores."),
            ("Mis sueños no están en mi nuevo iPhone", "Comprueba que iCloud está activado para L’autre nuit (Configuración › [tu nombre] › iCloud) y que “Guardar mis sueños solo en este iPhone” está desactivado en Perfil › Privacidad, y deja la app abierta un momento con Wi-Fi. También puedes restaurar un archivo de respaldo desde Perfil › Datos."),
            ("¿Cómo exporto mis sueños?", "Ve a Perfil › Datos: un archivo de respaldo (para restaurar en L’autre nuit), Markdown, un PDF para un rango de noches o un CSV para una hoja de cálculo."),
            ("¿Cómo borro mis datos?", "Borra un sueño desde su página, o todo desde Perfil › Datos. Borrar la app elimina sus datos de tu iPhone; para borrar también la copia de iCloud, ve a Configuración › [tu nombre] › iCloud › Administrar almacenamiento."),
            ("¿L’autre nuit es gratis?", "Sí, sin anuncios, sin suscripción y sin cuenta."),
        ],
        privacy='Para saber cómo L’autre nuit trata tu información, lee nuestra <a href="{privacy}">política de privacidad</a>.',
    ),
}

# ------------------------------------------------------------------ Privacy
PRIVACY = {
    "en": dict(
        title="Privacy policy — L’autre nuit",
        desc="L’autre nuit collects no data: no account, no analytics, no server. Your dreams stay on your iPhone and in your private iCloud.",
        h1="Privacy policy",
        lede="L’autre nuit collects no data. Your dreams, your voice and your sleep stay on your iPhone and, if you like, in your private iCloud. We never receive them.",
        body="""<p>This policy explains what information the L’autre nuit app for iPhone handles, and why. L’autre nuit is made by Wibeset, in Canada. Dreams are among the most intimate things you can write down, so the app is built to keep them with you.</p>

      <h2>Your dreams</h2>
      <p>Everything you keep in L’autre nuit is stored on your device:</p>
      <ul>
        <li>your dreams, with their titles, stories, elements (people, places, themes, emotions) and qualities;</li>
        <li>the audio of a dream, only when you choose to keep it;</li>
        <li>your intentions for the night and the nights you noted nothing;</li>
        <li>your levels, milestones and settings.</li>
      </ul>
      <p>If iCloud is turned on for L’autre nuit, this data is also synced with your private iCloud database, so you can find it on another iPhone. Apple keeps it under its own terms, and with Advanced Data Protection it is end-to-end encrypted. We have no server that keeps your data, and we can’t see it.</p>

      <h2>Your voice</h2>
      <p>To write down a dream, L’autre nuit uses the microphone and speech recognition on your iPhone only. When your language’s dictation isn’t available on the device yet, the app keeps the recording until it can transcribe it on the iPhone, then deletes it unless you chose to keep it. Your voice is never sent to us or to anyone else.</p>

      <h2>Apple Intelligence</h2>
      <p>On iPhones that support it, suggestions (a title, punctuation, the elements named in your story) come from Apple’s on-device model, without a network connection. L’autre nuit never interprets your dreams.</p>

      <h2>Apple Health</h2>
      <p>If you allow it, L’autre nuit reads your sleep analysis from Apple Health (duration, bedtime, wake-up, REM sleep) to show it next to your dreams. It reads it only, it never writes to Health, and this data is never sent to us or used for advertising. You can change this at any time in Settings › Privacy &amp; Security › Health › L’autre nuit.</p>

      <h2>Face ID</h2>
      <p>Your journal is locked by default. Face ID is handled by iOS: L’autre nuit only learns whether you were recognized, never your face.</p>

      <h2>Widgets and notifications</h2>
      <p>The widgets show your streak and, only if you turn it on, the title of a dream from the same night years ago. Like any widget, they can be seen by anyone who looks at your screen. Reminders (the morning, the evening intention, reality checks) never contain your dreams.</p>

      <h2>Sharing and exports</h2>
      <p>Backups and exports (Markdown, PDF, CSV) are created on your iPhone and only go where you choose to send them. Backup files aren’t encrypted: keep them somewhere safe.</p>

      <h2>Usage statistics and crash reports</h2>
      <p>L’autre nuit includes no third-party analytics, advertising or tracking tools, and makes no network call of its own. If you chose, in your iPhone’s settings, to share analytics with app developers, Apple may send us anonymous usage statistics and crash reports. They don’t identify you and don’t include your dreams. You can change this in Settings › Privacy &amp; Security › Analytics &amp; Improvements.</p>

      <h2>What we don’t do</h2>
      <ul>
        <li>We don’t ask for your name, your email address or an account.</li>
        <li>We don’t show ads or track you across other apps or websites.</li>
        <li>We don’t read, analyze, sell or share your dreams, your voice or your Health data.</li>
      </ul>

      <h2>Deleting your data</h2>
      <p>You can delete a dream, or everything, in the app (Profile › Data). Deleting L’autre nuit erases its data from your device; to erase the iCloud copy too, go to Settings › [your name] › iCloud › Manage Storage. Earlier device backups may still contain it until they’re replaced or deleted. Deleting L’autre nuit doesn’t touch your data in Apple Health.</p>

      <h2>Children</h2>
      <p>L’autre nuit collects no personal information, including from children.</p>

      <h2>Changes to this policy</h2>
      <p>If we change how L’autre nuit handles information, we’ll update this page and the date at the top. Significant changes will also be noted in the app’s release notes.</p>

      <h2>Contact us</h2>
      <p>Wibeset is responsible for privacy in L’autre nuit. For any privacy question or request, write to us at <a href="mailto:hello@wibeset.ca">hello@wibeset.ca</a>.</p>""",
    ),
    "fr": dict(
        title="Politique de confidentialité — L’autre nuit",
        desc="L’autre nuit ne collecte aucune donnée : pas de compte, pas d’analytique, pas de serveur. Tes rêves restent sur ton iPhone et dans ton iCloud privé.",
        h1="Politique de confidentialité",
        lede="L’autre nuit ne collecte aucune donnée. Tes rêves, ta voix et ton sommeil restent sur ton iPhone et, si tu veux, dans ton iCloud privé. Nous ne les recevons jamais.",
        body="""<p>Cette politique explique quelles informations l’app L’autre nuit pour iPhone traite, et pourquoi. L’autre nuit est faite par Wibeset, au Canada. Les rêves comptent parmi les choses les plus intimes qu’on puisse écrire : l’app est faite pour les garder avec toi.</p>

      <h2>Tes rêves</h2>
      <p>Tout ce que tu gardes dans L’autre nuit est stocké sur ton appareil :</p>
      <ul>
        <li>tes rêves, avec leurs titres, leurs récits, leurs éléments (personnes, lieux, thèmes, émotions) et leurs qualités ;</li>
        <li>l’audio d’un rêve, seulement quand tu choisis de le garder ;</li>
        <li>tes intentions pour la nuit et les nuits où rien ne t’est resté ;</li>
        <li>tes niveaux, tes jalons et tes réglages.</li>
      </ul>
      <p>Si iCloud est activé pour L’autre nuit, ces données sont aussi synchronisées avec ta base iCloud privée, pour les retrouver sur un autre iPhone. Apple les garde selon ses propres conditions et, avec la protection avancée des données, elles sont chiffrées de bout en bout. Nous n’avons aucun serveur qui garde tes données, et nous ne pouvons pas les voir.</p>

      <h2>Ta voix</h2>
      <p>Pour écrire un rêve, L’autre nuit utilise le micro et la reconnaissance vocale de ton iPhone seulement. Quand la dictée de ta langue n’est pas encore disponible sur l’appareil, l’app garde l’enregistrement jusqu’à pouvoir le transcrire sur l’iPhone, puis le supprime, sauf si tu as choisi de le garder. Ta voix n’est jamais envoyée, ni à nous ni à personne.</p>

      <h2>Apple Intelligence</h2>
      <p>Sur les iPhone compatibles, les suggestions (un titre, la ponctuation, les éléments nommés dans ton récit) viennent du modèle d’Apple sur l’appareil, sans connexion réseau. L’autre nuit n’interprète jamais tes rêves.</p>

      <h2>Santé</h2>
      <p>Si tu le permets, L’autre nuit lit ton analyse du sommeil dans Santé (durée, coucher, lever, sommeil paradoxal) pour la montrer à côté de tes rêves. Elle la lit seulement, n’écrit jamais dans Santé, et ces données ne nous sont jamais envoyées ni utilisées pour de la publicité. Tu peux changer ça à tout moment dans Réglages › Confidentialité et sécurité › Santé › L’autre nuit.</p>

      <h2>Face ID</h2>
      <p>Ton journal est verrouillé par défaut. Face ID est géré par iOS : L’autre nuit apprend seulement si tu as été reconnu, jamais ton visage.</p>

      <h2>Widgets et notifications</h2>
      <p>Les widgets montrent ta séquence et, seulement si tu l’actives, le titre d’un rêve de la même nuit il y a quelques années. Comme tout widget, ils sont visibles par quiconque regarde ton écran. Les rappels (le matin, l’intention du soir, les tests de réalité) ne contiennent jamais tes rêves.</p>

      <h2>Partage et exports</h2>
      <p>Les sauvegardes et les exports (Markdown, PDF, CSV) sont créés sur ton iPhone et ne vont que là où tu choisis de les envoyer. Les fichiers de sauvegarde ne sont pas chiffrés : garde-les en lieu sûr.</p>

      <h2>Statistiques d’utilisation et rapports de plantage</h2>
      <p>L’autre nuit n’inclut aucun outil tiers d’analytique, de publicité ou de suivi, et ne fait aucun appel réseau de son côté. Si tu as choisi, dans les réglages de ton iPhone, de partager l’analyse avec les développeurs, Apple peut nous envoyer des statistiques d’utilisation et des rapports de plantage anonymes. Ils ne t’identifient pas et ne contiennent pas tes rêves. Tu peux changer ça dans Réglages › Confidentialité et sécurité › Analyse et améliorations.</p>

      <h2>Ce qu’on ne fait pas</h2>
      <ul>
        <li>On ne te demande ni ton nom, ni ton adresse courriel, ni de compte.</li>
        <li>On n’affiche pas de pub et on ne te suit pas dans d’autres apps ou sites.</li>
        <li>On ne lit pas, n’analyse pas, ne vend pas et ne partage pas tes rêves, ta voix ou tes données de Santé.</li>
      </ul>

      <h2>Supprimer tes données</h2>
      <p>Tu peux supprimer un rêve, ou tout, dans l’app (Profil › Données). Supprimer L’autre nuit efface ses données de ton appareil ; pour effacer aussi la copie iCloud, va dans Réglages › [ton nom] › iCloud › Gérer le stockage. D’anciennes sauvegardes de l’appareil peuvent encore les contenir jusqu’à leur remplacement ou leur suppression. Supprimer L’autre nuit ne touche pas à tes données dans Santé.</p>

      <h2>Enfants</h2>
      <p>L’autre nuit ne collecte aucune information personnelle, y compris auprès des enfants.</p>

      <h2>Changements à cette politique</h2>
      <p>Si nous changeons la façon dont L’autre nuit traite les informations, nous mettrons à jour cette page et la date en haut. Les changements importants seront aussi notés dans les notes de version de l’app.</p>

      <h2>Nous écrire</h2>
      <p>Wibeset est responsable de la confidentialité dans L’autre nuit. Pour toute question ou demande, écris-nous à <a href="mailto:hello@wibeset.ca">hello@wibeset.ca</a>.</p>""",
    ),
    "es": dict(
        title="Política de privacidad — L’autre nuit",
        desc="L’autre nuit no recopila datos: sin cuenta, sin analíticas, sin servidor. Tus sueños se quedan en tu iPhone y en tu iCloud privado.",
        h1="Política de privacidad",
        lede="L’autre nuit no recopila datos. Tus sueños, tu voz y tu sueño se quedan en tu iPhone y, si quieres, en tu iCloud privado. Nunca los recibimos.",
        body="""<p>Esta política explica qué información trata la app L’autre nuit para iPhone, y por qué. L’autre nuit está hecha por Wibeset, en Canadá. Los sueños están entre lo más íntimo que se puede escribir: la app está hecha para que se queden contigo.</p>

      <h2>Tus sueños</h2>
      <p>Todo lo que guardas en L’autre nuit se almacena en tu dispositivo:</p>
      <ul>
        <li>tus sueños, con sus títulos, relatos, elementos (personas, lugares, temas, emociones) y cualidades;</li>
        <li>el audio de un sueño, solo cuando eliges guardarlo;</li>
        <li>tus intenciones para la noche y las noches en que no te quedó nada;</li>
        <li>tus niveles, logros y ajustes.</li>
      </ul>
      <p>Si iCloud está activado para L’autre nuit, estos datos también se sincronizan con tu base de datos privada de iCloud, para encontrarlos en otro iPhone. Apple los guarda según sus propias condiciones y, con la Protección de datos avanzada, están cifrados de extremo a extremo. No tenemos ningún servidor que guarde tus datos, y no podemos verlos.</p>

      <h2>Tu voz</h2>
      <p>Para escribir un sueño, L’autre nuit usa el micrófono y el reconocimiento de voz solo en tu iPhone. Cuando el dictado de tu idioma aún no está disponible en el dispositivo, la app guarda la grabación hasta poder transcribirla en el iPhone, y luego la borra, salvo que hayas elegido guardarla. Tu voz nunca se envía, ni a nosotros ni a nadie.</p>

      <h2>Apple Intelligence</h2>
      <p>En los iPhone compatibles, las sugerencias (un título, la puntuación, los elementos nombrados en tu relato) vienen del modelo de Apple en el dispositivo, sin conexión. L’autre nuit nunca interpreta tus sueños.</p>

      <h2>Salud</h2>
      <p>Si lo permites, L’autre nuit lee tu análisis del sueño en Salud (duración, hora de dormir, hora de despertar, sueño REM) para mostrarlo junto a tus sueños. Solo lo lee, nunca escribe en Salud, y estos datos nunca se nos envían ni se usan para publicidad. Puedes cambiarlo cuando quieras en Configuración › Privacidad y seguridad › Salud › L’autre nuit.</p>

      <h2>Face ID</h2>
      <p>Tu diario está bloqueado por defecto. Face ID lo gestiona iOS: L’autre nuit solo sabe si fuiste reconocido, nunca tu cara.</p>

      <h2>Widgets y notificaciones</h2>
      <p>Los widgets muestran tu racha y, solo si lo activas, el título de un sueño de la misma noche hace años. Como cualquier widget, puede verlos quien mire tu pantalla. Los recordatorios (la mañana, la intención de la noche, las pruebas de realidad) nunca contienen tus sueños.</p>

      <h2>Compartir y exportar</h2>
      <p>Los respaldos y las exportaciones (Markdown, PDF, CSV) se crean en tu iPhone y solo van adonde tú decidas enviarlos. Los archivos de respaldo no están cifrados: guárdalos en un lugar seguro.</p>

      <h2>Estadísticas de uso e informes de errores</h2>
      <p>L’autre nuit no incluye herramientas de analíticas, publicidad o seguimiento de terceros, y no se conecta a la red por su cuenta. Si elegiste, en la configuración de tu iPhone, compartir análisis con los desarrolladores, Apple puede enviarnos estadísticas de uso e informes de errores anónimos. No te identifican y no incluyen tus sueños. Puedes cambiarlo en Configuración › Privacidad y seguridad › Análisis y mejoras.</p>

      <h2>Lo que no hacemos</h2>
      <ul>
        <li>No te pedimos tu nombre, tu correo ni una cuenta.</li>
        <li>No mostramos anuncios ni te seguimos en otras apps o sitios web.</li>
        <li>No leemos, analizamos, vendemos ni compartimos tus sueños, tu voz ni tus datos de Salud.</li>
      </ul>

      <h2>Borrar tus datos</h2>
      <p>Puedes borrar un sueño, o todo, en la app (Perfil › Datos). Borrar L’autre nuit elimina sus datos de tu dispositivo; para borrar también la copia de iCloud, ve a Configuración › [tu nombre] › iCloud › Administrar almacenamiento. Los respaldos anteriores del dispositivo pueden contenerlos hasta que se reemplacen o se borren. Borrar L’autre nuit no toca tus datos en Salud.</p>

      <h2>Menores</h2>
      <p>L’autre nuit no recopila información personal, tampoco de menores.</p>

      <h2>Cambios en esta política</h2>
      <p>Si cambiamos la forma en que L’autre nuit trata la información, actualizaremos esta página y la fecha de arriba. Los cambios importantes también se indicarán en las notas de versión de la app.</p>

      <h2>Escríbenos</h2>
      <p>Wibeset es responsable de la privacidad en L’autre nuit. Para cualquier pregunta o solicitud, escríbenos a <a href="mailto:hello@wibeset.ca">hello@wibeset.ca</a>.</p>""",
    ),
}

# ------------------------------------------------------------------ Guides
# Each guide: its slug in each language, then its words. `crumb` names it in the breadcrumb and lists,
# `guide` is the one line under it in the lists. Keep the advice general and plainly worded: no promises,
# no medical claims, and only the app's real features.
GUIDES = [
    dict(
        key="remember",
        slug={"en": "how-to-remember-your-dreams", "fr": "se-souvenir-de-ses-reves", "es": "como-recordar-los-suenos"},
        related=["journal", "lucid"],
        en=dict(
            title="How to remember your dreams — L’autre nuit",
            desc="Why dreams fade on waking, and simple habits to remember more of them: stay still, note them right away, set an intention, keep at it.",
            crumb="How to remember your dreams", guide="Why dreams fade on waking, and what helps you keep them.",
            h1="How to remember your dreams",
            lede="Everyone dreams every night. Most dreams simply fade in the first minutes after waking. Remembering them is mostly a matter of catching them in time, and of telling your mind it matters.",
            body="""<h2>Why dreams fade so fast</h2>
      <p>A dream is easy to lose: as soon as you wake up, your attention turns to the day, and the memory of the night fades within minutes. People who say they never dream usually dream as much as anyone else; they just don’t catch their dreams before they go.</p>

      <h2>Stay still for a moment</h2>
      <p>When you wake up, keep your eyes closed and don’t move yet. Ask yourself: what was I just dreaming? Follow the thread back from the last image. Even a feeling or a single place is a start, and it often pulls more of the dream with it.</p>

      <h2>Note it right away, even a fragment</h2>
      <p>Write or say your dream before anything else: before your phone, before getting up. A fragment counts. Noting the mornings when nothing stayed with you counts too: it keeps the habit going.</p>
      <p>In L’autre nuit, the “Note a dream” control opens the capture screen from Control Center, the Lock Screen or the Action button, already listening. The screen stays black and dim red so it won’t wake you up, and the dream saves itself if you fall back asleep.</p>

      <h2>Set an intention before sleep</h2>
      <p>Before you fall asleep, tell yourself plainly that you want to remember your dreams tonight. Many dreamers find this simple intention helps. L’autre nuit lets you write an intention for the night, with a reminder in the evening if you like.</p>

      <h2>Keep at it</h2>
      <p>Recall usually improves as you practise: the more often you note your dreams, the more you tend to catch. Keep a regular sleep schedule when you can, and be patient with nights that leave nothing. In L’autre nuit, your recall rate shows the share of nights followed that gave a dream, and your streak forgives one missed night a week.</p>""",
        ),
        fr=dict(
            title="Comment se souvenir de ses rêves — L’autre nuit",
            desc="Pourquoi les rêves s’effacent au réveil, et des gestes simples pour s’en souvenir davantage : rester immobile, noter tout de suite, poser une intention, persévérer.",
            crumb="Se souvenir de ses rêves", guide="Pourquoi les rêves s’effacent au réveil, et ce qui aide à les garder.",
            h1="Comment se souvenir de ses rêves",
            lede="Tout le monde rêve, chaque nuit. La plupart des rêves s’effacent simplement dans les premières minutes après le réveil. S’en souvenir, c’est surtout les attraper à temps, et dire à son esprit que ça compte.",
            body="""<h2>Pourquoi les rêves s’effacent si vite</h2>
      <p>Un rêve se perd facilement : dès le réveil, l’attention se tourne vers la journée, et le souvenir de la nuit s’efface en quelques minutes. Ceux qui disent ne jamais rêver rêvent souvent autant que les autres ; ils n’attrapent simplement pas leurs rêves avant qu’ils partent.</p>

      <h2>Reste immobile un moment</h2>
      <p>Au réveil, garde les yeux fermés et ne bouge pas tout de suite. Demande-toi : de quoi est-ce que je rêvais ? Remonte le fil depuis la dernière image. Même une impression ou un seul lieu, c’est un début, et ça ramène souvent le reste du rêve.</p>

      <h2>Note-le tout de suite, même un fragment</h2>
      <p>Écris ou dis ton rêve avant tout le reste : avant ton téléphone, avant de te lever. Un fragment compte. Noter les matins où rien ne t’est resté compte aussi : ça entretient l’habitude.</p>
      <p>Dans L’autre nuit, la commande « Noter un rêve » ouvre l’écran de capture depuis le Centre de contrôle, l’écran verrouillé ou le bouton Action, déjà à l’écoute. L’écran reste noir et rouge sombre pour ne pas te réveiller, et le rêve se garde seul si tu te rendors.</p>

      <h2>Pose une intention avant de dormir</h2>
      <p>Avant de t’endormir, dis-toi simplement que tu veux te souvenir de tes rêves cette nuit. Beaucoup de rêveurs trouvent que cette intention aide. L’autre nuit te permet d’écrire une intention pour la nuit, avec un rappel le soir si tu veux.</p>

      <h2>Persévère</h2>
      <p>Le souvenir s’améliore souvent avec la pratique : plus tu notes tes rêves, plus tu as tendance à en attraper. Garde des heures de sommeil régulières quand tu peux, et sois patient avec les nuits qui ne laissent rien. Dans L’autre nuit, ton taux de souvenir montre la part des nuits suivies qui ont donné un rêve, et ta séquence pardonne une nuit manquée par semaine.</p>""",
        ),
        es=dict(
            title="Cómo recordar los sueños — L’autre nuit",
            desc="Por qué los sueños se borran al despertar, y gestos sencillos para recordar más: quedarse quieto, anotar enseguida, fijar una intención, perseverar.",
            crumb="Cómo recordar los sueños", guide="Por qué los sueños se borran al despertar, y qué ayuda a guardarlos.",
            h1="Cómo recordar los sueños",
            lede="Todo el mundo sueña cada noche. La mayoría de los sueños simplemente se borran en los primeros minutos tras despertar. Recordarlos es sobre todo atraparlos a tiempo, y decirle a tu mente que importa.",
            body="""<h2>Por qué los sueños se borran tan rápido</h2>
      <p>Un sueño se pierde con facilidad: en cuanto despiertas, tu atención se va al día, y el recuerdo de la noche se borra en minutos. Quienes dicen que nunca sueñan suelen soñar tanto como los demás; simplemente no atrapan sus sueños antes de que se vayan.</p>

      <h2>Quédate quieto un momento</h2>
      <p>Al despertar, mantén los ojos cerrados y no te muevas todavía. Pregúntate: ¿qué estaba soñando? Sigue el hilo hacia atrás desde la última imagen. Incluso una sensación o un solo lugar es un comienzo, y a menudo trae consigo más del sueño.</p>

      <h2>Anótalo enseguida, aunque sea un fragmento</h2>
      <p>Escribe o di tu sueño antes que nada: antes del teléfono, antes de levantarte. Un fragmento cuenta. Anotar las mañanas en que no te quedó nada también cuenta: mantiene el hábito.</p>
      <p>En L’autre nuit, el control “Anotar un sueño” abre la pantalla de captura desde el Centro de control, la pantalla bloqueada o el botón de Acción, ya escuchando. La pantalla se queda negra y rojo tenue para no despertarte, y el sueño se guarda solo si vuelves a dormirte.</p>

      <h2>Fija una intención antes de dormir</h2>
      <p>Antes de dormirte, dite con sencillez que quieres recordar tus sueños esta noche. Muchos soñadores sienten que esta intención ayuda. L’autre nuit te deja escribir una intención para la noche, con un recordatorio por la tarde si quieres.</p>

      <h2>Persevera</h2>
      <p>El recuerdo suele mejorar con la práctica: cuanto más anotas tus sueños, más tiendes a atrapar. Mantén horarios de sueño regulares cuando puedas, y ten paciencia con las noches que no dejan nada. En L’autre nuit, tu tasa de recuerdo muestra la parte de las noches seguidas que dieron un sueño, y tu racha perdona una noche perdida por semana.</p>""",
        ),
    ),
    dict(
        key="journal",
        slug={"en": "dream-journal-app", "fr": "journal-de-reves", "es": "diario-de-suenos"},
        related=["remember", "lucid"],
        en=dict(
            title="How to keep a dream journal on iPhone — L’autre nuit",
            desc="What to write in a dream journal, how to keep one half-asleep, and why patterns appear over time. A private dream journal for iPhone, with no account.",
            crumb="Keeping a dream journal", guide="What to write down, how to keep at it, and what a journal shows over time.",
            h1="How to keep a dream journal",
            lede="A dream journal is a simple thing: each morning, what you dreamt. Kept for a few weeks, it becomes something more: a record of the people, places and themes your nights come back to.",
            body="""<h2>What to write down</h2>
      <p>First the story, in your own words, as it comes: you can fix it later. Then, if you have a moment, the details that make a dream yours:</p>
      <ul>
        <li>the people, places and themes in it;</li>
        <li>how it felt: joy, fear, wonder, sadness;</li>
        <li>whether you knew you were dreaming (a lucid dream), or whether it was a nightmare;</li>
        <li>how clear it was: a fragment, a scene, or a whole story.</li>
      </ul>

      <h2>Make it easy at 4 a.m.</h2>
      <p>The best journal is the one you can keep half-asleep. Speaking is faster than typing in the dark: L’autre nuit opens from Control Center, the Lock Screen, the Action button or Siri, and writes your dream as you tell it, on the iPhone. The details can wait for the morning, in “To complete”.</p>

      <h2>Watch what comes back</h2>
      <p>Over weeks, some things return: a house, a person, a feeling of being late. Seeing them gathered is often the most surprising part of a journal. L’autre nuit groups each element with every dream it appears in, and lets you link a dream to an earlier one it echoes. It doesn’t tell you what they mean: that’s yours to decide.</p>

      <h2>Keep it private</h2>
      <p>A dream journal is among the most personal things you can write. Choose a place you trust. L’autre nuit has no account and no server, locks your journal with Face ID by default, and keeps your dreams on your iPhone and in your private iCloud. You can export them at any time, in Markdown, PDF or CSV.</p>""",
        ),
        fr=dict(
            title="Tenir un journal de rêves sur iPhone — L’autre nuit",
            desc="Quoi écrire dans un journal de rêves, comment le tenir à moitié endormi, et pourquoi des motifs apparaissent avec le temps. Un journal de rêves privé pour iPhone, sans compte.",
            crumb="Tenir un journal de rêves", guide="Quoi noter, comment s’y tenir, et ce qu’un journal montre avec le temps.",
            h1="Comment tenir un journal de rêves",
            lede="Un journal de rêves, c’est simple : chaque matin, ce dont tu as rêvé. Tenu quelques semaines, il devient autre chose : la trace des personnes, des lieux et des thèmes vers lesquels tes nuits reviennent.",
            body="""<h2>Quoi noter</h2>
      <p>D’abord le récit, avec tes mots, comme il vient : tu pourras le corriger plus tard. Puis, si tu as un moment, les détails qui font d’un rêve le tien :</p>
      <ul>
        <li>les personnes, les lieux et les thèmes ;</li>
        <li>ce que tu as ressenti : joie, peur, émerveillement, tristesse ;</li>
        <li>si tu savais que tu rêvais (un rêve lucide), ou si c’était un cauchemar ;</li>
        <li>à quel point il était net : un fragment, une scène ou toute une histoire.</li>
      </ul>

      <h2>Rends-le facile à 4 h du matin</h2>
      <p>Le meilleur journal est celui qu’on peut tenir à moitié endormi. Parler va plus vite que taper dans le noir : L’autre nuit s’ouvre depuis le Centre de contrôle, l’écran verrouillé, le bouton Action ou Siri, et écrit ton rêve pendant que tu le racontes, sur l’iPhone. Les détails peuvent attendre le matin, dans « À compléter ».</p>

      <h2>Regarde ce qui revient</h2>
      <p>Au fil des semaines, certaines choses reviennent : une maison, une personne, l’impression d’être en retard. Les voir rassemblées est souvent ce qui surprend le plus dans un journal. L’autre nuit regroupe chaque élément avec tous les rêves où il apparaît, et te permet de relier un rêve à un rêve plus ancien qu’il rappelle. Elle ne te dit pas ce qu’ils veulent dire : c’est à toi d’en décider.</p>

      <h2>Garde-le pour toi</h2>
      <p>Un journal de rêves compte parmi les choses les plus personnelles qu’on puisse écrire. Choisis un endroit de confiance. L’autre nuit n’a ni compte ni serveur, verrouille ton journal avec Face ID par défaut, et garde tes rêves sur ton iPhone et dans ton iCloud privé. Tu peux les exporter à tout moment, en Markdown, PDF ou CSV.</p>""",
        ),
        es=dict(
            title="Cómo llevar un diario de sueños en iPhone — L’autre nuit",
            desc="Qué escribir en un diario de sueños, cómo llevarlo medio dormido y por qué aparecen patrones con el tiempo. Un diario de sueños privado para iPhone, sin cuenta.",
            crumb="Llevar un diario de sueños", guide="Qué anotar, cómo mantenerlo y lo que un diario muestra con el tiempo.",
            h1="Cómo llevar un diario de sueños",
            lede="Un diario de sueños es algo sencillo: cada mañana, lo que soñaste. Llevado unas semanas, se vuelve algo más: el registro de las personas, los lugares y los temas a los que vuelven tus noches.",
            body="""<h2>Qué anotar</h2>
      <p>Primero el relato, con tus palabras, como venga: puedes corregirlo después. Luego, si tienes un momento, los detalles que hacen tuyo un sueño:</p>
      <ul>
        <li>las personas, los lugares y los temas;</li>
        <li>lo que sentiste: alegría, miedo, asombro, tristeza;</li>
        <li>si sabías que soñabas (un sueño lúcido), o si fue una pesadilla;</li>
        <li>qué tan nítido fue: un fragmento, una escena o toda una historia.</li>
      </ul>

      <h2>Hazlo fácil a las 4 de la mañana</h2>
      <p>El mejor diario es el que puedes llevar medio dormido. Hablar es más rápido que escribir a oscuras: L’autre nuit se abre desde el Centro de control, la pantalla bloqueada, el botón de Acción o Siri, y escribe tu sueño mientras lo cuentas, en el iPhone. Los detalles pueden esperar a la mañana, en “Por completar”.</p>

      <h2>Mira lo que vuelve</h2>
      <p>Con las semanas, algunas cosas regresan: una casa, una persona, la sensación de llegar tarde. Verlas reunidas suele ser lo que más sorprende de un diario. L’autre nuit agrupa cada elemento con todos los sueños en los que aparece, y te deja enlazar un sueño con otro anterior que recuerda. No te dice qué significan: eso lo decides tú.</p>

      <h2>Guárdalo para ti</h2>
      <p>Un diario de sueños está entre lo más personal que se puede escribir. Elige un lugar de confianza. L’autre nuit no tiene cuenta ni servidor, bloquea tu diario con Face ID por defecto y guarda tus sueños en tu iPhone y en tu iCloud privado. Puedes exportarlos cuando quieras, en Markdown, PDF o CSV.</p>""",
        ),
    ),
    dict(
        key="lucid",
        slug={"en": "lucid-dreaming-reality-checks", "fr": "reve-lucide-tests-de-realite", "es": "sueno-lucido-pruebas-de-realidad"},
        related=["remember", "journal"],
        en=dict(
            title="Lucid dreaming: reality checks and a dream journal — L’autre nuit",
            desc="What a lucid dream is, and the simple practices many lucid dreamers use: remembering your dreams, reality checks during the day and an intention before sleep.",
            crumb="Lucid dreaming", guide="What a lucid dream is, and the practices that lucid dreamers use.",
            h1="Lucid dreaming: reality checks and a dream journal",
            lede="A lucid dream is a dream in which you realize you’re dreaming. Some people have them spontaneously; many others practise to have them more often. The practices are simple, and they start with remembering your dreams.",
            body="""<h2>Start by remembering your dreams</h2>
      <p>You can’t enjoy a lucid dream you don’t remember. A dream journal is the usual first step: it trains your recall, and it shows you the places and situations that keep coming back in your dreams, which are good cues to notice you’re dreaming. Read <a href="{guide:remember}">how to remember your dreams</a>.</p>

      <h2>Reality checks during the day</h2>
      <p>A reality check is a small test you do several times a day while asking yourself, sincerely, “Am I dreaming?” The idea is that the habit carries over into your dreams. Common ones:</p>
      <ul>
        <li>look at your hands, and count your fingers;</li>
        <li>read a line of text, look away, and read it again;</li>
        <li>pinch your nose and try to breathe through it;</li>
        <li>look at the time, then look again.</li>
      </ul>
      <p>In a dream, text and clocks tend to change, and you may find you can breathe with your nose pinched. L’autre nuit can remind you to do a reality check a few times a day, between the hours you choose.</p>

      <h2>An intention before sleep</h2>
      <p>As you fall asleep, many lucid dreamers repeat a plain intention, such as “Next time I’m dreaming, I’ll notice I’m dreaming”, picturing a recent dream and the moment they would have realized it. L’autre nuit lets you write your intention for the night, with an evening reminder.</p>

      <h2>Follow your progress, gently</h2>
      <p>Lucid dreams come and go; a few a month is already a lot for most people. In L’autre nuit, mark a dream as lucid, with how much control you had, and follow how often it happens in Sky. And sleep comes first: a practice that keeps you from sleeping well isn’t worth it.</p>""",
        ),
        fr=dict(
            title="Rêve lucide : tests de réalité et journal de rêves — L’autre nuit",
            desc="Ce qu’est un rêve lucide, et les pratiques simples qu’utilisent beaucoup de rêveurs lucides : se souvenir de ses rêves, des tests de réalité le jour et une intention avant de dormir.",
            crumb="Rêve lucide", guide="Ce qu’est un rêve lucide, et les pratiques des rêveurs lucides.",
            h1="Rêve lucide : tests de réalité et journal de rêves",
            lede="Un rêve lucide, c’est un rêve dans lequel tu te rends compte que tu rêves. Certains en font spontanément ; beaucoup d’autres s’entraînent pour en faire plus souvent. Les pratiques sont simples, et elles commencent par se souvenir de ses rêves.",
            body="""<h2>Commence par te souvenir de tes rêves</h2>
      <p>Un rêve lucide dont on ne se souvient pas ne sert pas à grand-chose. Le journal de rêves est la première étape habituelle : il entraîne ton souvenir, et il te montre les lieux et les situations qui reviennent dans tes rêves, de bons indices pour remarquer que tu rêves. Lis <a href="{guide:remember}">comment se souvenir de ses rêves</a>.</p>

      <h2>Des tests de réalité pendant la journée</h2>
      <p>Un test de réalité est un petit geste que tu fais plusieurs fois par jour en te demandant sincèrement : « Est-ce que je rêve ? » L’idée est que l’habitude passe dans tes rêves. Les plus courants :</p>
      <ul>
        <li>regarder tes mains, et compter tes doigts ;</li>
        <li>lire une ligne de texte, détourner les yeux, et la relire ;</li>
        <li>te pincer le nez et essayer de respirer par le nez ;</li>
        <li>regarder l’heure, puis la regarder encore.</li>
      </ul>
      <p>En rêve, le texte et l’heure ont tendance à changer, et tu peux découvrir que tu respires le nez pincé. L’autre nuit peut te rappeler de faire un test de réalité quelques fois par jour, entre les heures que tu choisis.</p>

      <h2>Une intention avant de dormir</h2>
      <p>En s’endormant, beaucoup de rêveurs lucides répètent une intention simple, comme « La prochaine fois que je rêve, je remarquerai que je rêve », en imaginant un rêve récent et le moment où ils s’en seraient rendu compte. L’autre nuit te permet d’écrire ton intention pour la nuit, avec un rappel le soir.</p>

      <h2>Suis tes progrès, sans forcer</h2>
      <p>Les rêves lucides vont et viennent ; quelques-uns par mois, c’est déjà beaucoup pour la plupart des gens. Dans L’autre nuit, marque un rêve comme lucide, avec le contrôle que tu avais, et suis combien de fois ça arrive dans Ciel. Et le sommeil passe en premier : une pratique qui t’empêche de bien dormir n’en vaut pas la peine.</p>""",
        ),
        es=dict(
            title="Sueño lúcido: pruebas de realidad y diario de sueños — L’autre nuit",
            desc="Qué es un sueño lúcido, y las prácticas sencillas que usan muchos soñadores lúcidos: recordar tus sueños, pruebas de realidad de día y una intención antes de dormir.",
            crumb="Sueño lúcido", guide="Qué es un sueño lúcido, y las prácticas de los soñadores lúcidos.",
            h1="Sueño lúcido: pruebas de realidad y diario de sueños",
            lede="Un sueño lúcido es un sueño en el que te das cuenta de que estás soñando. Algunas personas los tienen de forma espontánea; muchas otras practican para tenerlos más a menudo. Las prácticas son sencillas, y empiezan por recordar tus sueños.",
            body="""<h2>Empieza por recordar tus sueños</h2>
      <p>Un sueño lúcido que no recuerdas no sirve de mucho. El diario de sueños es el primer paso habitual: entrena tu recuerdo y te muestra los lugares y las situaciones que vuelven en tus sueños, buenas pistas para notar que sueñas. Lee <a href="{guide:remember}">cómo recordar los sueños</a>.</p>

      <h2>Pruebas de realidad durante el día</h2>
      <p>Una prueba de realidad es un pequeño gesto que haces varias veces al día mientras te preguntas, en serio: “¿Estoy soñando?” La idea es que el hábito pase a tus sueños. Las más comunes:</p>
      <ul>
        <li>mirarte las manos y contar los dedos;</li>
        <li>leer una línea de texto, apartar la vista y volver a leerla;</li>
        <li>taparte la nariz e intentar respirar por ella;</li>
        <li>mirar la hora, y luego mirarla otra vez.</li>
      </ul>
      <p>En un sueño, el texto y la hora tienden a cambiar, y puedes descubrir que respiras con la nariz tapada. L’autre nuit puede recordarte hacer una prueba de realidad algunas veces al día, entre las horas que elijas.</p>

      <h2>Una intención antes de dormir</h2>
      <p>Al dormirse, muchos soñadores lúcidos repiten una intención sencilla, como “La próxima vez que sueñe, me daré cuenta de que sueño”, imaginando un sueño reciente y el momento en que se habrían dado cuenta. L’autre nuit te deja escribir tu intención para la noche, con un recordatorio por la tarde.</p>

      <h2>Sigue tu progreso, sin forzar</h2>
      <p>Los sueños lúcidos van y vienen; unos pocos al mes ya es mucho para la mayoría. En L’autre nuit, marca un sueño como lúcido, con cuánto control tenías, y sigue cuántas veces pasa en Cielo. Y el descanso va primero: una práctica que no te deja dormir bien no vale la pena.</p>""",
        ),
    ),
]

# ------------------------------------------------------------------ llms.txt
LLMS_INTRO = """# L’autre nuit

> L’autre nuit is a free dream journal for iPhone, in French, English and Spanish. It is built to catch a dream in under ten seconds on waking, half-asleep and in the dark: a control in Control Center, on the Lock Screen or on the Action button (or Siri) opens a black and dim-red capture screen that writes the dream as it is told, with dictation on the device only. Later, the dreamer adds a title, people, places, themes and emotions, and whether the dream was lucid or a nightmare; over time the app shows what comes back. It never interprets dreams. No account, no ads, no data collected: dreams stay on the iPhone and in the user's private iCloud, behind Face ID. Made by Wibeset in Canada.

Key facts:

- Platform: iPhone only (not available on Android or the web). Coming soon to the App Store.
- Price: free, with no ads, no subscription and no account.
- Capture: Control Center, Lock Screen and Action button control, Lock Screen widget, Siri and Shortcuts; on-device dictation (audio kept until transcribed when the language model is missing, then kept only if the user chooses); saves on its own after a silence.
- Journal: nights from 6 p.m. to 6 p.m., drafts to complete later, elements (people, places, themes, emotions) gathered across dreams, recurring dreams linked, lucid dreams (with control) and nightmares marked.
- Apple Intelligence: on supported iPhones, on-device suggestions of a title, punctuation and named elements; optional.
- Statistics: recall rate, lucid dreams, nightmares, emotions over time, sleep read from Apple Health (read only), forgiving streaks (one missed night per week), fifteen levels from Sleeper to Oneironaut, eighteen milestones, a year in review.
- Reminders: a morning reminder, an evening intention and reality-check reminders for lucid dreaming.
- Privacy: no analytics, tracking or server; the app makes no network call; Face ID lock on by default; the developer never receives dreams or audio.
- Data: backup file, Markdown, PDF and CSV export.
- Suite: by the makers of Coutume (habits), Reliure (reading), Arpente (walking), Porcom (movies and TV) and Dernier Verre (cocktails).
"""
