class ThirdPlaceResolver:

    def resolve(self, slot, qualified, used):

        # Si no es un slot de tercer lugar
        if not slot.startswith("3"):
            return qualified.get(slot)

        # Ejemplo:
        # "3ABCD" -> ["A","B","C","D"]
        groups = list(slot[1:])

        for group in groups:

            key = f"3{group}"

            if key in qualified and key not in used:

                used.add(key)

                return qualified.get(key)

        raise ValueError(f"No se pudo resolver {slot}")