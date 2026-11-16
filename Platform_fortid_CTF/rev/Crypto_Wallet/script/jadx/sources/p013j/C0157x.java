package p013j;

import C.g;
import P.e;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import android.widget.TextView;
import p004d.a;

/* JADX INFO: renamed from: j.x, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0157x {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final TextView f2807a;
    public final g b;

    public C0157x(TextView textView) {
        this.f2807a = textView;
        this.b = new g(textView);
    }

    public final void a(AttributeSet attributeSet, int i2) {
        TypedArray typedArrayObtainStyledAttributes = this.f2807a.getContext().obtainStyledAttributes(attributeSet, a.f1982i, i2, 0);
        try {
            boolean z2 = typedArrayObtainStyledAttributes.hasValue(14) ? typedArrayObtainStyledAttributes.getBoolean(14, true) : true;
            typedArrayObtainStyledAttributes.recycle();
            c(z2);
        } catch (Throwable th) {
            typedArrayObtainStyledAttributes.recycle();
            throw th;
        }
    }

    public final void b(boolean z2) {
        ((e) this.b.b).S(z2);
    }

    public final void c(boolean z2) {
        ((e) this.b.b).T(z2);
    }
}
