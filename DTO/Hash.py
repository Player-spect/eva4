import bcrypt

class Hash:
    def hash_text(self, text:str):
        code = bcrypt.gensalt()
        hashed = bcrypt.hashpw(text.encode('utf-8'), code)
        return hashed

    def hash_validation(self,text, text_hashed):
        return bcrypt.checkpw(text.encode('utf-8'), text_hashed.encode('utf-8'))

if __name__ == '__main__':
    pass