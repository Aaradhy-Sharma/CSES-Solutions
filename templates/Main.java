// =======================
// Java CP Template
// =======================

import java.util.*;
import java.io.*;

public class Main {

    // Constants
    static final int MOD = 1_000_000_007;
    static final long INF = Long.MAX_VALUE / 4;

    // Fast I/O
    static BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    static PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
    static StringTokenizer st;

    // =======================
    // Input Helpers
    // =======================

    static String next() throws IOException {
        while (st == null || !st.hasMoreTokens()) {
            st = new StringTokenizer(br.readLine());
        }
        return st.nextToken();
    }

    static int nextInt() throws IOException {
        return Integer.parseInt(next());
    }

    static long nextLong() throws IOException {
        return Long.parseLong(next());
    }

    static int[] readArray(int n) throws IOException {
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = nextInt();
        return a;
    }

    // =======================
    // Utility Functions
    // =======================

    static long gcd(long a, long b) {
        return b == 0 ? a : gcd(b, a % b);
    }

    static long lcm(long a, long b) {
        return a / gcd(a, b) * b;
    }

    // =======================
    // Main Logic
    // =======================

    static void solve() throws IOException {

    }

    // =======================
    // Entry Point
    // =======================

    public static void main(String[] args) throws IOException {
        solve();
        out.flush();
    }
}
