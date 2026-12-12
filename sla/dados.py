import artes

LOCAIS = {
    "casa": {
        "titulo": "A Sua Casa",
        "descricao": "Os restos fumegantes da tua antiga bancada estao ao canto. Há um bau de metal e o teu computador ligado.",
        "arte": artes.ARTE_CASA,
        "vizinhos": ["praca"],
    },
    "praca": {
        "titulo": "Praca do Kernel",
        "descricao": "Centro da vila digital. Ao redor: Casa, Feiticeira, Laboratorio, Arquivo C, Torre GNU e Templo Antigo.",
        "arte": artes.ARTE_PRACA,
        "vizinhos": ["casa", "feiticeira", "laboratorio", "arquivo_c", "torre_gnu", "templo"],
    },
    "feiticeira": {
        "titulo": "Cabana da Feiticeira Kathleen Booth", #Criadora do Assembly
        "descricao": "Frascos brilhantes de sintaxe pura borbulham nas prateleiras. A feiticeira observa-te em silencio.",
        "arte": artes.ARTE_LOJA,
        "vizinhos": ["praca"],
    },
    "laboratorio": {
        "titulo": "Laboratorio do Kernel",
        "descricao": "Servidores piscam sem parar. Linus Torvalds guarda o primeiro fragmento do repositorio.", #Meu pai Linus Tovarlds
        "arte": artes.ARTE_LINUS,
        "vizinhos": ["praca"],
    },
    "arquivo_c": {
        "titulo": "Arquivo C Original",
        "descricao": "Terminais antigos emitem pulsos de baixo nivel. Dennis Ritchie protege um fragmento essencial.", #titio Denis
        "arte": artes.ARTE_DENNIS,
        "vizinhos": ["praca"],
    },
    "torre_gnu": {
        "titulo": "Torre do GNU (não UNIX)", #Essa ref só nerd pega
        "descricao": "Estantes de manuais e compiladores cercam o salao. Richard Stallman defende outro fragmento.", #O goat Stallman
        "arte": artes.ARTE_STALLMAN,
        "vizinhos": ["praca"],
    },
    "templo": {
        "titulo": "Templo do Codigo Antigo",
        "descricao": "Colunas de terminais cercam o altar onde Grace Hopper guarda o ultimo fragmento antes da revelacao.", #Menção honrosa ao COBOL
        "arte": artes.ARTE_GRACE,
        "vizinhos": ["praca"],
    },
}

BOSSES = {
    "linus": {
        "id": "linus",
        "nome": "Linus Torvalds",
        "hp": 60,
        "forca": 7,
        "exp": 35,
        "bits_recompensa": 20,
        "repo_url": "git://memoria.local/parte1-kernel.git",
        "arquivo_repo": "parte1_kernel.c",
        "arte": artes.ARTE_LINUS,
    },
    "dennis": {
        "id": "dennis",
        "nome": "Dennis Ritchie",
        "hp": 75,
        "forca": 9,
        "exp": 45,
        "bits_recompensa": 25,
        "repo_url": "git://memoria.local/parte2-linguagem-c.git",
        "arquivo_repo": "parte2_c_core.c",
        "arte": artes.ARTE_DENNIS,
    },
    "stallman": {
        "id": "stallman",
        "nome": "Richard Stallman",
        "hp": 90,
        "forca": 11,
        "exp": 55,
        "bits_recompensa": 30,
        "repo_url": "git://memoria.local/parte3-ferramentas.git",
        "arquivo_repo": "parte3_ferramentas.sh",
        "arte": artes.ARTE_STALLMAN,
    },
    "grace": {
        "id": "grace",
        "nome": "Grace Hopper",
        "hp": 105,
        "forca": 13,
        "exp": 70,
        "bits_recompensa": 40,
        "repo_url": "git://memoria.local/parte4-compilador.git",
        "arquivo_repo": "parte4_compilador.hc",
        "arte": artes.ARTE_GRACE,
    },
    "impostor": {
        "id": "impostor",
        "nome": "Bob Adalberto Terceiro Secundario (O Impostor)",
        "hp": 140,
        "forca": 17,
        "exp": 160,
        "bits_recompensa": 100,
        "repo_url": "git://memoria.local/memoria-original.git",
        "arquivo_repo": "templo_os_core.hc",
        "arte": artes.ARTE_IMPOSTOR,
    },
}