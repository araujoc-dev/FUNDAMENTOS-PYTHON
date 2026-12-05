def escreva(msg):
    tam = len(msg)+4
    print('~'*tam)
    print(f"  {msg}")
    print('~'*tam)
text=str(input("Mensagem: "))
escreva(text)