package K;

import android.text.TextUtils;
import android.view.View;

/* JADX INFO: renamed from: K.w, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0030w extends AbstractC0032y {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f475e;

    public C0030w(int i2, Class cls, int i3, int i4, int i5) {
        this.f475e = i5;
        this.f477a = i2;
        this.f479d = cls;
        this.f478c = i3;
        this.b = i4;
    }

    @Override // K.AbstractC0032y
    public final Object b(View view) {
        switch (this.f475e) {
            case 0:
                return Boolean.valueOf(E.c(view));
            case 1:
                return E.a(view);
            default:
                return Boolean.valueOf(E.b(view));
        }
    }

    @Override // K.AbstractC0032y
    public final void c(View view, Object obj) {
        switch (this.f475e) {
            case 0:
                E.f(view, ((Boolean) obj).booleanValue());
                break;
            case 1:
                E.e(view, (CharSequence) obj);
                break;
            default:
                E.d(view, ((Boolean) obj).booleanValue());
                break;
        }
    }

    @Override // K.AbstractC0032y
    public final boolean e(Object obj, Object obj2) {
        switch (this.f475e) {
            case 0:
                Boolean bool = (Boolean) obj;
                Boolean bool2 = (Boolean) obj2;
                return !((bool != null && bool.booleanValue()) == (bool2 != null && bool2.booleanValue()));
            case 1:
                return !TextUtils.equals((CharSequence) obj, (CharSequence) obj2);
            default:
                Boolean bool3 = (Boolean) obj;
                Boolean bool4 = (Boolean) obj2;
                return !((bool3 != null && bool3.booleanValue()) == (bool4 != null && bool4.booleanValue()));
        }
    }
}
