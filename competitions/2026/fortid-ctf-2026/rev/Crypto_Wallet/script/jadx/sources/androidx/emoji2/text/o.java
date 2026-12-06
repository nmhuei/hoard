package androidx.emoji2.text;

import java.nio.ByteBuffer;

/* JADX INFO: loaded from: classes.dex */
public final class o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f1208a = 1;
    public final r b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public r f1209c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public r f1210d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1211e;
    public int f;

    public o(r rVar) {
        this.b = rVar;
        this.f1209c = rVar;
    }

    public final void a() {
        this.f1208a = 1;
        this.f1209c = this.b;
        this.f = 0;
    }

    public final boolean b() {
        Q.a aVarC = this.f1209c.b.c();
        int iA = aVarC.a(6);
        return !(iA == 0 || ((ByteBuffer) aVarC.f479d).get(iA + aVarC.f477a) == 0) || this.f1211e == 65039;
    }
}
