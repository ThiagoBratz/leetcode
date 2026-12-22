class Solution:
    def alternateDigitSum(self, n: int) -> int:
        numero = n
        quantidade = 0

        while numero > 0:
            quantidade = quantidade + 1
            numero = numero // 10

        sinal = 1

        if quantidade % 2 == 0:
            sinal = -1

        resultado = 0
        numero = n

        while numero > 0:
            ultimo_digito = numero % 10
            resultado = resultado + (ultimo_digito * sinal)
            sinal = sinal * -1
            numero = numero // 10

        return resultado
