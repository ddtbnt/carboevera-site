# Language Architecture

Registry (EN/FR/VI, extensible) -> language engines (English Word DNA, French phonetique/conjugaison, Vietnamese syllable/tone) -> shared services (progression, age adaptation, assessment, audio via speechSynthesis, activities, accessibility, local progress) -> multilingual engine (concept mapping) -> experience (hub/engine, comparison reserved for deep lessons) -> governance.

Three independent dimensions: interface language (route /vi|en|fr/), learning language, support language. Changing UI never changes learning language or erases progress (localStorage ce-language-explorer.v1). Implementation: tools/language_explorer.py generates entry + 3 engine pages per UI language and site/learn/language-explorer-registry.json; runs after apply_learning_hub in pages workflow.
