package androidx.fragment.app;

import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class P implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f1309a;
    public final /* synthetic */ Q b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ C0067i f1310c;

    public /* synthetic */ P(C0067i c0067i, Q q2, int i2) {
        this.f1309a = i2;
        this.f1310c = c0067i;
        this.b = q2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f1309a) {
            case 0:
                ArrayList arrayList = this.f1310c.b;
                Q q2 = this.b;
                if (arrayList.contains(q2)) {
                    X.d.a(q2.f1312c.f1390E, q2.f1311a);
                }
                break;
            default:
                C0067i c0067i = this.f1310c;
                ArrayList arrayList2 = c0067i.b;
                Q q3 = this.b;
                arrayList2.remove(q3);
                c0067i.f1357c.remove(q3);
                break;
        }
    }
}
