package K;

import android.os.Build;
import android.view.View;
import java.nio.ByteBuffer;

/* JADX INFO: renamed from: K.y, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractC0032y {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f477a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f478c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Object f479d;

    public AbstractC0032y() {
        if (F0.e.b == null) {
            F0.e.b = new F0.e(6);
        }
    }

    public int a(int i2) {
        if (i2 < this.f478c) {
            return ((ByteBuffer) this.f479d).getShort(this.b + i2);
        }
        return 0;
    }

    public abstract Object b(View view);

    public abstract void c(View view, Object obj);

    public void d(View view, Object obj) {
        Object tag;
        C0010b c0010b;
        if (Build.VERSION.SDK_INT >= this.b) {
            c(view, obj);
            return;
        }
        if (Build.VERSION.SDK_INT >= this.b) {
            tag = b(view);
        } else {
            tag = view.getTag(this.f477a);
            if (!((Class) this.f479d).isInstance(tag)) {
                tag = null;
            }
        }
        if (e(tag, obj)) {
            View.AccessibilityDelegate accessibilityDelegateC = J.c(view);
            if (accessibilityDelegateC == null) {
                c0010b = null;
            } else {
                c0010b = accessibilityDelegateC instanceof C0009a ? ((C0009a) accessibilityDelegateC).f428a : new C0010b(accessibilityDelegateC);
            }
            if (c0010b == null) {
                c0010b = new C0010b();
            }
            J.l(view, c0010b);
            view.setTag(this.f477a, obj);
            J.g(view, this.f478c);
        }
    }

    public abstract boolean e(Object obj, Object obj2);
}
