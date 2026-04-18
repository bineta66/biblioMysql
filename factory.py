from documents import Livre, Magazine

class DocumentFactory:
    _types = {
        "Livre": Livre,
        "Magazine": Magazine
    }

    @classmethod
    def create(cls, type_name, *args):
        if type_name not in cls._types:
            raise ValueError("Type inconnu")
        return cls._types[type_name](*args)