# Phishing-tool threat modelling and defensive validation | EN / FR

## English

### Purpose and decision
NexPhisher is treated in this portfolio as a phishing and credential-theft threat exemplar, not as an approved production testing dependency. Its ability to present deceptive login pages and collect submitted information creates material legal, privacy and operational risks. This lab therefore does not provide deployment instructions, credential-harvesting workflows, public tunnelling, impersonation templates or instructions for sending lures.

The relevant defensive use is to improve detection, identity protection, incident response and security-awareness governance in Lab 3 (Detection and Response) and Lab 5 (Zero Trust IAM).

### Safe exercise design
- Use a pre-generated, clearly labelled phishing simulation artefact or synthetic email/URL dataset.
- Keep the exercise inside an isolated, organisation-controlled environment with written approval, named participants, a fixed window and a stop procedure.
- Use synthetic identities and non-reusable dummy passwords. Do not collect, transmit, store or inspect real credentials, session cookies, MFA codes or personal data.
- Do not expose a clone page to the public internet, use a public tunnel, impersonate a real third-party service, or deliver unsolicited messages.
- Measure reporting behaviour, detection coverage, time to triage, containment and user learning. Do not rank or shame individual employees.

### Defensive detection and response evidence
Monitor and correlate:
- Newly registered or lookalike domains and suspicious DNS/TLS changes.
- Unexpected reverse-proxy or tunnelling services and unusual outbound connections.
- Identity-provider events such as unfamiliar sign-in properties, repeated failures, impossible travel signals and unusual MFA prompts.
- Endpoint/browser telemetry showing access to suspicious login pages or execution of downloaded scripts.
- Mail-gateway detections, user reports, URL detonation verdicts and blocklist matches.

Preserve the original message and headers, URL reputation evidence, DNS/TLS observations, identity-provider audit events, endpoint timeline, analyst decisions and containment actions. Revoke sessions and rotate credentials only when compromise is reasonably suspected; follow the organisation's approved identity incident procedure.

### Acceptance criteria
- Written authorisation and privacy review.
- No real credential or MFA data collected.
- No public phishing infrastructure or external delivery.
- Detection rules tested with benign synthetic indicators.
- Incident timeline and evidence handling validated.
- Lessons learned and awareness outcomes recorded without punitive individual profiling.

## Français

### Finalité et décision
NexPhisher est traité dans ce portfolio comme un exemple de menace d'hameçonnage et de vol d'identifiants, et non comme une dépendance de test approuvée pour la production. Sa capacité à présenter de fausses pages de connexion et à collecter les informations saisies crée des risques juridiques, opérationnels et relatifs à la vie privée. Ce laboratoire ne fournit donc aucune instruction de déploiement, de collecte d'identifiants, de tunnel public, de modèle d'usurpation ou d'envoi de leurres.

L'usage défensif pertinent consiste à améliorer la détection, la protection des identités, la réponse aux incidents et la gouvernance de la sensibilisation dans les Labs 3 (Détection et réponse) et 5 (IAM Zero Trust).

### Conception d'un exercice sûr
- Utiliser un artefact de simulation pré-généré et clairement identifié ou un jeu de données d'e-mails/URL synthétiques.
- Maintenir l'exercice dans un environnement isolé contrôlé par l'organisation, avec approbation écrite, participants identifiés, fenêtre définie et procédure d'arrêt.
- Utiliser des identités synthétiques et des mots de passe factices non réutilisables. Ne jamais collecter, transmettre, stocker ou examiner de vrais identifiants, cookies de session, codes MFA ou données personnelles.
- Ne pas exposer de page clonée sur Internet, utiliser de tunnel public, usurper un service tiers réel ou envoyer des messages non sollicités.
- Mesurer les signalements, la couverture de détection, le délai de triage, le confinement et les apprentissages. Ne pas classer ni stigmatiser individuellement les salariés.

### Preuves de détection et de réponse
Surveiller et corréler :
- Les domaines récemment enregistrés ou ressemblants et les changements DNS/TLS suspects.
- Les services inattendus de reverse proxy ou de tunnellisation et les connexions sortantes inhabituelles.
- Les événements du fournisseur d'identité : propriétés de connexion inhabituelles, échecs répétés, signaux de déplacement impossible et sollicitations MFA anormales.
- La télémétrie des terminaux/navigateurs indiquant l'accès à des pages de connexion suspectes ou l'exécution de scripts téléchargés.
- Les détections de la passerelle mail, signalements utilisateurs, verdicts d'analyse d'URL et correspondances avec les listes de blocage.

Préserver le message original et ses en-têtes, les preuves de réputation de l'URL, observations DNS/TLS, journaux d'audit IAM, chronologie du terminal, décisions analyste et actions de confinement. Révoquer les sessions et renouveler les identifiants uniquement lorsqu'une compromission est raisonnablement suspectée, conformément à la procédure approuvée.

### Critères d'acceptation
- Autorisation écrite et revue de confidentialité.
- Aucune collecte de véritables identifiants ou données MFA.
- Aucune infrastructure d'hameçonnage publique ni diffusion externe.
- Règles de détection testées avec des indicateurs synthétiques bénins.
- Chronologie d'incident et traitement des preuves validés.
- Retours d'expérience et résultats de sensibilisation consignés sans profilage individuel punitif.
