from datetime import date

from animal.animal import Animal


animal = Animal("cachorro", "latindo")
animal.fazer_acao(date.today())
animal.fazer_acao(date.fromisoformat("2026-01-12"))
