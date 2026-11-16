package F0;

import android.graphics.Matrix;
import android.graphics.Path;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class u {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public float f166a;
    public float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f167c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float f168d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float f169e;
    public final ArrayList f = new ArrayList();
    public final ArrayList g = new ArrayList();

    public u() {
        d(0.0f, 270.0f, 0.0f);
    }

    public final void a(float f) {
        float f2 = this.f168d;
        if (f2 == f) {
            return;
        }
        float f3 = ((f - f2) + 360.0f) % 360.0f;
        if (f3 > 180.0f) {
            return;
        }
        float f4 = this.b;
        float f5 = this.f167c;
        q qVar = new q(f4, f5, f4, f5);
        qVar.f = this.f168d;
        qVar.g = f3;
        this.g.add(new o(qVar));
        this.f168d = f;
    }

    public final void b(Matrix matrix, Path path) {
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((s) arrayList.get(i2)).a(matrix, path);
        }
    }

    public final void c(float f, float f2) {
        r rVar = new r();
        rVar.b = f;
        rVar.f163c = f2;
        this.f.add(rVar);
        p pVar = new p(rVar, this.b, this.f167c);
        float fB = pVar.b() + 270.0f;
        float fB2 = pVar.b() + 270.0f;
        a(fB);
        this.g.add(pVar);
        this.f168d = fB2;
        this.b = f;
        this.f167c = f2;
    }

    public final void d(float f, float f2, float f3) {
        this.f166a = f;
        this.b = 0.0f;
        this.f167c = f;
        this.f168d = f2;
        this.f169e = (f2 + f3) % 360.0f;
        this.f.clear();
        this.g.clear();
    }
}
