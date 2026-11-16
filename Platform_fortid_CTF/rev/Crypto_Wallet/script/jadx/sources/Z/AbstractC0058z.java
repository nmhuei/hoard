package Z;

import android.graphics.Rect;
import android.view.View;

/* JADX INFO: renamed from: Z.z, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractC0058z {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f873a;
    public final Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Object f874c;

    public AbstractC0058z(L l2) {
        this.f873a = Integer.MIN_VALUE;
        this.f874c = new Rect();
        this.b = l2;
    }

    public static AbstractC0058z a(L l2, int i2) {
        if (i2 == 0) {
            return new C0057y(l2, 0);
        }
        if (i2 == 1) {
            return new C0057y(l2, 1);
        }
        throw new IllegalArgumentException("invalid orientation");
    }

    public abstract int b(View view);

    public abstract int c(View view);

    public abstract int d(View view);

    public abstract int e(View view);

    public abstract int f();

    public abstract int g();

    public abstract int h();

    public abstract int i();

    public abstract int j();

    public abstract int k();

    public abstract int l();

    public int m() {
        if (Integer.MIN_VALUE == this.f873a) {
            return 0;
        }
        return l() - this.f873a;
    }

    public abstract int n(View view);

    public abstract int o(View view);

    public abstract void p(int i2);

    public AbstractC0058z(androidx.emoji2.text.h hVar) {
        this.f873a = 0;
        this.f874c = new androidx.emoji2.text.d();
        this.b = hVar;
    }
}
