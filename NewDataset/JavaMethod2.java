public class JavaMethod2 {
    public static int square(int x) {
        int result = x * x;
        return result;
    }

    public static void main(String[] args) {
        System.out.println("2^2 = " + square(2));
        System.out.println("3^2 = " + square(3));
    }
}
