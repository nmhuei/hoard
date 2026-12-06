package p009h;

import E.a;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.util.Log;
import android.view.InflateException;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import java.lang.reflect.Constructor;
import java.lang.reflect.Method;
import p011i.o;
import p011i.p;
import p011i.t;

/* JADX INFO: loaded from: classes.dex */
public final class g {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public CharSequence f2390A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public CharSequence f2391B;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public final /* synthetic */ h f2394E;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Menu f2395a;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f2399h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2400i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f2401j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public CharSequence f2402k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public CharSequence f2403l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f2404m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public char f2405n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f2406o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public char f2407p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f2408q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f2409r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f2410s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public boolean f2411t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f2412u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f2413v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public int f2414w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public String f2415x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public String f2416y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public p f2417z;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public ColorStateList f2392C = null;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public PorterDuff.Mode f2393D = null;
    public int b = 0;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f2396c = 0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f2397d = 0;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f2398e = 0;
    public boolean f = true;
    public boolean g = true;

    public g(h hVar, Menu menu) {
        this.f2394E = hVar;
        this.f2395a = menu;
    }

    public final Object a(String str, Class[] clsArr, Object[] objArr) {
        try {
            Constructor<?> constructor = Class.forName(str, false, this.f2394E.f2420c.getClassLoader()).getConstructor(clsArr);
            constructor.setAccessible(true);
            return constructor.newInstance(objArr);
        } catch (Exception e2) {
            Log.w("SupportMenuInflater", "Cannot instantiate class: " + str, e2);
            return null;
        }
    }

    public final void b(MenuItem menuItem) {
        boolean z2 = false;
        menuItem.setChecked(this.f2410s).setVisible(this.f2411t).setEnabled(this.f2412u).setCheckable(this.f2409r >= 1).setTitleCondensed(this.f2403l).setIcon(this.f2404m);
        int i2 = this.f2413v;
        if (i2 >= 0) {
            menuItem.setShowAsAction(i2);
        }
        String str = this.f2416y;
        h hVar = this.f2394E;
        if (str != null) {
            if (hVar.f2420c.isRestricted()) {
                throw new IllegalStateException("The android:onClick attribute cannot be used within a restricted context");
            }
            if (hVar.f2421d == null) {
                hVar.f2421d = h.a(hVar.f2420c);
            }
            Object obj = hVar.f2421d;
            String str2 = this.f2416y;
            f fVar = new f();
            fVar.f2389a = obj;
            Class<?> cls = obj.getClass();
            try {
                fVar.b = cls.getMethod(str2, f.f2388c);
                menuItem.setOnMenuItemClickListener(fVar);
            } catch (Exception e2) {
                InflateException inflateException = new InflateException("Couldn't resolve menu item onClick handler " + str2 + " in class " + cls.getName());
                inflateException.initCause(e2);
                throw inflateException;
            }
        }
        if (this.f2409r >= 2) {
            if (menuItem instanceof o) {
                o oVar = (o) menuItem;
                oVar.f2555x = (oVar.f2555x & (-5)) | 4;
            } else if (menuItem instanceof t) {
                t tVar = (t) menuItem;
                try {
                    Method method = tVar.f2564d;
                    a aVar = tVar.f2563c;
                    if (method == null) {
                        tVar.f2564d = aVar.getClass().getDeclaredMethod("setExclusiveCheckable", Boolean.TYPE);
                    }
                    tVar.f2564d.invoke(aVar, Boolean.TRUE);
                } catch (Exception e3) {
                    Log.w("MenuItemWrapper", "Error while calling setExclusiveCheckable", e3);
                }
            }
        }
        String str3 = this.f2415x;
        if (str3 != null) {
            menuItem.setActionView((View) a(str3, h.f2418e, hVar.f2419a));
            z2 = true;
        }
        int i3 = this.f2414w;
        if (i3 > 0) {
            if (z2) {
                Log.w("SupportMenuInflater", "Ignoring attribute 'itemActionViewLayout'. Action view already specified.");
            } else {
                menuItem.setActionView(i3);
            }
        }
        p pVar = this.f2417z;
        if (pVar != null) {
            if (menuItem instanceof a) {
                ((a) menuItem).b(pVar);
            } else {
                Log.w("MenuItemCompat", "setActionProvider: item does not implement SupportMenuItem; ignoring");
            }
        }
        CharSequence charSequence = this.f2390A;
        boolean z3 = menuItem instanceof a;
        if (z3) {
            ((a) menuItem).setContentDescription(charSequence);
        } else {
            menuItem.setContentDescription(charSequence);
        }
        CharSequence charSequence2 = this.f2391B;
        if (z3) {
            ((a) menuItem).setTooltipText(charSequence2);
        } else {
            menuItem.setTooltipText(charSequence2);
        }
        char c2 = this.f2405n;
        int i4 = this.f2406o;
        if (z3) {
            ((a) menuItem).setAlphabeticShortcut(c2, i4);
        } else {
            menuItem.setAlphabeticShortcut(c2, i4);
        }
        char c3 = this.f2407p;
        int i5 = this.f2408q;
        if (z3) {
            ((a) menuItem).setNumericShortcut(c3, i5);
        } else {
            menuItem.setNumericShortcut(c3, i5);
        }
        PorterDuff.Mode mode = this.f2393D;
        if (mode != null) {
            if (z3) {
                ((a) menuItem).setIconTintMode(mode);
            } else {
                menuItem.setIconTintMode(mode);
            }
        }
        ColorStateList colorStateList = this.f2392C;
        if (colorStateList != null) {
            if (z3) {
                ((a) menuItem).setIconTintList(colorStateList);
            } else {
                menuItem.setIconTintList(colorStateList);
            }
        }
    }
}
