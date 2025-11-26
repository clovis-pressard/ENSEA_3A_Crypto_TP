from Crypto.Hash import MD5
from Crypto.Hash import SHA1

testText=["ENSEA","eNSEA","eNSeA","EN5EA"]

hach_MD5 = MD5.new()
hach_SHA1 = SHA1.new()


## ==============================================
## Function

def exercice1(): 
    print("==================================")

    for text in testText:
        
        hach_MD5.update(text.encode('utf-8'))
        print("MD5  : " + hach_MD5.hexdigest() + " pour le texte " + text)

        hach_SHA1.update(text.encode('utf-8'))
        print("SHA1 : " + hach_SHA1.hexdigest() + " pour le texte " + text)

    print("==================================")


## ==============================================
## Call Function
exercice1()