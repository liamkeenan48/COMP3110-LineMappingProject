public void bar() {
    // print report
    if (report == null) {   // ❌ BUG: wrong condition
        println(report);
    }
}