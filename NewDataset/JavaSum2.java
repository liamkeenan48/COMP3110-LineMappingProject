public class JavaSum2 {
    public static int sum(int[] arr) {
        int total = 0;
        for (int x : arr) {
            total += x;
        }
        System.out.println("Sum = " + total);
        return total;
    }
}
