
public class Main{

    public static void main(String[] args) {
        int sum = 0;

        int num1 = 1;
        int num2 = 2;
        int temp = 0;

        while (num1 < 4000000){
            System.out.println(num1);

            if (num1 % 2 == 0){
                sum += num1;
            }
            
            temp = num2; //Salva o segundo numero antes de ser alterado
            num2 = num1 + num2; //Calcula o proximo numero da sequencia
            num1 = temp; //O anterior se torna o que era o temporario (Antigo num 2)

        }

        System.out.println("Soma: " + sum);
}

}

