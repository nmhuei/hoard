package com.fortid.cryptowallet;

import T0.c;

/* JADX INFO: loaded from: classes.dex */
public final class VicinityResult {
    private final boolean inVicinity;
    private final String message;

    public VicinityResult(boolean z2, String str) {
        c.e(str, "message");
        this.inVicinity = z2;
        this.message = str;
    }

    public static /* synthetic */ VicinityResult copy$default(VicinityResult vicinityResult, boolean z2, String str, int i2, Object obj) {
        if ((i2 & 1) != 0) {
            z2 = vicinityResult.inVicinity;
        }
        if ((i2 & 2) != 0) {
            str = vicinityResult.message;
        }
        return vicinityResult.copy(z2, str);
    }

    public final boolean component1() {
        return this.inVicinity;
    }

    public final String component2() {
        return this.message;
    }

    public final VicinityResult copy(boolean z2, String str) {
        c.e(str, "message");
        return new VicinityResult(z2, str);
    }

    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof VicinityResult)) {
            return false;
        }
        VicinityResult vicinityResult = (VicinityResult) obj;
        return this.inVicinity == vicinityResult.inVicinity && c.a(this.message, vicinityResult.message);
    }

    public final boolean getInVicinity() {
        return this.inVicinity;
    }

    public final String getMessage() {
        return this.message;
    }

    public int hashCode() {
        return this.message.hashCode() + (Boolean.hashCode(this.inVicinity) * 31);
    }

    public String toString() {
        return "VicinityResult(inVicinity=" + this.inVicinity + ", message=" + this.message + ")";
    }
}
