try:
    from Crypto.Hash import MD5,SHA1
except ModuleNotFoundError:
    from Cryptodome.Hash import MD5,SHA1
    
testText=["ENSEA","eNSEA","eNSeA","EN5EA"]

hach_MD5 = MD5.new()
hach_SHA1 = SHA1.new()


## ==============================================
## Function

def exercice1(): 
    print("==================================")
    print("Question 1.1 :")
    for text in testText:
        print("\nTexte à hacher : " + text)

        hach_MD5.update(text.encode('utf-8'))
        print("MD5  : " + hach_MD5.hexdigest())

        hach_SHA1.update(text.encode('utf-8'))
        print("SHA1 : " + hach_SHA1.hexdigest())

        print("----------------------------------")

    print("==================================")
    print("Question 1.2 :")

    textLong="L'ENSEA est une grande école d'ingénieurs " \
    "située à Cergy, en France. Elle est réputée pour son " \
    "excellence académique et son engagement envers la " \
    "recherche et l'innovation dans le domaine des sciences " \
    "et technologies de l'information."

    hach_MD5.update(textLong.encode('utf-8'))
    print("MD5  : " + hach_MD5.hexdigest())
    hach_SHA1.update(textLong.encode('utf-8'))
    print("SHA1 : " + hach_SHA1.hexdigest())

    print("==================================")
    print("Question 1.2 :")

    textLong2="B'ENSEA est une grande école d'ingénieurs " \
    "située à Cergy, en France. Elle est réputée pour son " \
    "excellence académique et son engagement envers la " \
    "recherche et l'innovation dans le domaine des sciences " \
    "et technologies de l'information."

    hach_MD5.update(textLong2.encode('utf-8'))
    print("MD5  : " + hach_MD5.hexdigest())
    hach_SHA1.update(textLong2.encode('utf-8'))
    print("SHA1 : " + hach_SHA1.hexdigest())

## ==============================================
## Call Function
exercice1()