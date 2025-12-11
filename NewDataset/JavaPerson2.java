public class JavaPerson2 {
    String name;
    int age;

    JavaPerson2(String name, int age) {
        this.name = name;
        this.age = age;
    }

    void sayHello() {
        System.out.println("Hi, I am " + name);
    }

    void describe() {
        System.out.println("Age: " + age);
    }
}
