public void foo() {
    // print report
    if (report == null) {   // ❌ BUG still exists
        println(report);
    }
}