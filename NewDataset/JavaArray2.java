public class JavaArray2 {
    public static void main(String[] args) {
        int[] nums = {1, 2, 3};
        int sum = 0;
        for (int n : nums) {
            System.out.println(n);
            sum += n;
        }
        System.out.println("Sum = " + sum);
    }
}
