
import secrets 
import string

class ShortCodeGenerator:
    def __init__(self):
        self.short_code=None

    def generate_short_code(self,length=6):
        # A-Z , a-z , 0-9
        short_code=""
        alphabet=string.ascii_letters + string.digits
        for _ in range(length):
            short_code+=secrets.choice(alphabet)

        return short_code




