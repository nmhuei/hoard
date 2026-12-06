package I;

/* JADX INFO: loaded from: classes.dex */
public final class a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final byte[] f263e = new byte[1792];

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final CharSequence f264a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f265c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public char f266d;

    static {
        for (int i2 = 0; i2 < 1792; i2++) {
            f263e[i2] = Character.getDirectionality(i2);
        }
    }

    public a(CharSequence charSequence) {
        this.f264a = charSequence;
        this.b = charSequence.length();
    }

    public final byte a() {
        int i2 = this.f265c - 1;
        CharSequence charSequence = this.f264a;
        char cCharAt = charSequence.charAt(i2);
        this.f266d = cCharAt;
        if (Character.isLowSurrogate(cCharAt)) {
            int iCodePointBefore = Character.codePointBefore(charSequence, this.f265c);
            this.f265c -= Character.charCount(iCodePointBefore);
            return Character.getDirectionality(iCodePointBefore);
        }
        this.f265c--;
        char c2 = this.f266d;
        return c2 < 1792 ? f263e[c2] : Character.getDirectionality(c2);
    }
}
