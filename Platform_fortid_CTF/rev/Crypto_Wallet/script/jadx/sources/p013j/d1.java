package p013j;

import android.graphics.drawable.Drawable;
import android.text.TextUtils;
import android.view.View;
import android.view.Window;
import androidx.appcompat.widget.Toolbar;

/* JADX INFO: loaded from: classes.dex */
public final class d1 implements InterfaceC0135l0 {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public Toolbar f2703a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public View f2704c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Drawable f2705d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Drawable f2706e;
    public Drawable f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public CharSequence f2707h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public CharSequence f2708i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public CharSequence f2709j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public Window.Callback f2710k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f2711l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public C0132k f2712m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f2713n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public Drawable f2714o;

    public final void a(int i2) {
        View view;
        int i3 = this.b ^ i2;
        this.b = i2;
        if (i3 != 0) {
            if ((i3 & 4) != 0) {
                if ((i2 & 4) != 0) {
                    b();
                }
                int i4 = this.b & 4;
                Toolbar toolbar = this.f2703a;
                if (i4 != 0) {
                    Drawable drawable = this.f;
                    if (drawable == null) {
                        drawable = this.f2714o;
                    }
                    toolbar.setNavigationIcon(drawable);
                } else {
                    toolbar.setNavigationIcon((Drawable) null);
                }
            }
            if ((i3 & 3) != 0) {
                c();
            }
            int i5 = i3 & 8;
            Toolbar toolbar2 = this.f2703a;
            if (i5 != 0) {
                if ((i2 & 8) != 0) {
                    toolbar2.setTitle(this.f2707h);
                    toolbar2.setSubtitle(this.f2708i);
                } else {
                    toolbar2.setTitle((CharSequence) null);
                    toolbar2.setSubtitle((CharSequence) null);
                }
            }
            if ((i3 & 16) == 0 || (view = this.f2704c) == null) {
                return;
            }
            if ((i2 & 16) != 0) {
                toolbar2.addView(view);
            } else {
                toolbar2.removeView(view);
            }
        }
    }

    public final void b() {
        if ((this.b & 4) != 0) {
            boolean zIsEmpty = TextUtils.isEmpty(this.f2709j);
            Toolbar toolbar = this.f2703a;
            if (zIsEmpty) {
                toolbar.setNavigationContentDescription(this.f2713n);
            } else {
                toolbar.setNavigationContentDescription(this.f2709j);
            }
        }
    }

    public final void c() {
        Drawable drawable;
        int i2 = this.b;
        if ((i2 & 2) == 0) {
            drawable = null;
        } else if ((i2 & 1) == 0 || (drawable = this.f2706e) == null) {
            drawable = this.f2705d;
        }
        this.f2703a.setLogo(drawable);
    }
}
