package com.fortid.cryptowallet;

/* JADX INFO: loaded from: classes.dex */
public final class NativeVerifier {
    public static final NativeVerifier INSTANCE = new NativeVerifier();

    static {
        System.loadLibrary("walletverify");
    }

    private NativeVerifier() {
    }

    public final native boolean hasPerfectMatching(boolean[] zArr);

    public final native double[] targetCoordinates();
}
