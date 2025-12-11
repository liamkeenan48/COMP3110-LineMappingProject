public void foo() {
    // print out report
    if (report != null) {   // ✅ FIXED
        println(report);
    }
}