package p006e;

import G.f;
import G.g;
import K.B;
import K.C0018j;
import K.InterfaceC0017i;
import K.J;
import K.K;
import android.R;
import android.app.Activity;
import android.app.Dialog;
import android.app.UiModeManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.ContextWrapper;
import android.content.pm.ActivityInfo;
import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.location.LocationManager;
import android.media.AudioManager;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.LocaleList;
import android.text.TextUtils;
import android.util.AndroidRuntimeException;
import android.util.AttributeSet;
import android.util.Log;
import android.util.TypedValue;
import android.view.KeyCharacterMap;
import android.view.KeyEvent;
import android.view.LayoutInflater;
import android.view.MenuItem;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.widget.FrameLayout;
import android.widget.PopupWindow;
import android.widget.TextView;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;
import androidx.appcompat.widget.ActionBarContextView;
import androidx.appcompat.widget.ActionBarOverlayLayout;
import androidx.appcompat.widget.ActionMenuView;
import androidx.appcompat.widget.ContentFrameLayout;
import androidx.appcompat.widget.Toolbar;
import androidx.fragment.app.AbstractC0065g;
import androidx.lifecycle.EnumC0089m;
import androidx.lifecycle.r;
import java.lang.ref.WeakReference;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.LinkedHashSet;
import java.util.Locale;
import java.util.WeakHashMap;
import p009h.a;
import p009h.c;
import p009h.h;
import p011i.i;
import p011i.k;
import p011i.m;
import p011i.o;
import p013j.C0124g;
import p013j.C0132k;
import p013j.C0151u;
import p013j.InterfaceC0133k0;
import p013j.InterfaceC0135l0;
import p013j.Y0;
import p013j.d1;
import p013j.i1;
import p023o.j;

/* JADX INFO: loaded from: classes.dex */
public final class z extends n implements k, LayoutInflater.Factory2 {

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public static final j f2192h0 = new j(0);

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public static final int[] f2193i0 = {R.attr.windowBackground};

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public static final boolean f2194j0 = !"robolectric".equals(Build.FINGERPRINT);

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public ViewGroup f2195A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public TextView f2196B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public View f2197C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public boolean f2198D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public boolean f2199E;
    public boolean F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public boolean f2200G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public boolean f2201H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public boolean f2202I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public boolean f2203J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public boolean f2204K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public y[] f2205L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public y f2206M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public boolean f2207N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public boolean f2208O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public boolean f2209P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public boolean f2210Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public Configuration f2211R;

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public final int f2212S;

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public int f2213T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public int f2214U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public boolean f2215V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public v f2216W;

    /* JADX INFO: renamed from: X, reason: collision with root package name */
    public v f2217X;

    /* JADX INFO: renamed from: Y, reason: collision with root package name */
    public boolean f2218Y;

    /* JADX INFO: renamed from: Z, reason: collision with root package name */
    public int f2219Z;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public boolean f2221b0;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public Rect f2222c0;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public Rect f2223d0;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public C f2224e0;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public OnBackInvokedDispatcher f2225f0;
    public OnBackInvokedCallback g0;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final Object f2226j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final Context f2227k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public Window f2228l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public u f2229m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final Object f2230n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public J f2231o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public h f2232p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public CharSequence f2233q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public InterfaceC0133k0 f2234r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public p f2235s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public p f2236t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public a f2237u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public ActionBarContextView f2238v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public PopupWindow f2239w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public o f2240x;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public boolean f2242z;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public K f2241y = null;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public final o f2220a0 = new o(this, 0);

    public z(Context context, Window window, InterfaceC0105i interfaceC0105i, Object obj) {
        AbstractActivityC0104h abstractActivityC0104h = null;
        this.f2212S = -100;
        this.f2227k = context;
        this.f2226j = obj;
        if (obj instanceof Dialog) {
            while (context != null) {
                if (!(context instanceof AbstractActivityC0104h)) {
                    if (!(context instanceof ContextWrapper)) {
                        break;
                    } else {
                        context = ((ContextWrapper) context).getBaseContext();
                    }
                } else {
                    abstractActivityC0104h = (AbstractActivityC0104h) context;
                    break;
                }
            }
            if (abstractActivityC0104h != null) {
                this.f2212S = ((z) abstractActivityC0104h.l()).f2212S;
            }
        }
        if (this.f2212S == -100) {
            j jVar = f2192h0;
            Integer num = (Integer) jVar.get(this.f2226j.getClass().getName());
            if (num != null) {
                this.f2212S = num.intValue();
                jVar.remove(this.f2226j.getClass().getName());
            }
        }
        if (window != null) {
            m(window);
        }
        C0151u.d();
    }

    public static f n(Context context) {
        f fVar;
        f fVar2;
        if (Build.VERSION.SDK_INT >= 33 || (fVar = n.f2162c) == null) {
            return null;
        }
        f fVarB = s.b(context.getApplicationContext().getResources().getConfiguration());
        g gVar = fVar.f173a;
        if (gVar.f174a.isEmpty()) {
            fVar2 = f.b;
        } else {
            LinkedHashSet linkedHashSet = new LinkedHashSet();
            int i2 = 0;
            while (i2 < fVarB.f173a.f174a.size() + gVar.f174a.size()) {
                Locale locale = i2 < gVar.f174a.size() ? gVar.f174a.get(i2) : fVarB.f173a.f174a.get(i2 - gVar.f174a.size());
                if (locale != null) {
                    linkedHashSet.add(locale);
                }
                i2++;
            }
            fVar2 = new f(new g(new LocaleList((Locale[]) linkedHashSet.toArray(new Locale[linkedHashSet.size()]))));
        }
        return fVar2.f173a.f174a.isEmpty() ? fVarB : fVar2;
    }

    public static Configuration s(Context context, int i2, f fVar, Configuration configuration, boolean z2) {
        int i3;
        if (i2 == 1) {
            i3 = 16;
        } else if (i2 != 2) {
            i3 = z2 ? 0 : context.getApplicationContext().getResources().getConfiguration().uiMode & 48;
        } else {
            i3 = 32;
        }
        Configuration configuration2 = new Configuration();
        configuration2.fontScale = 0.0f;
        if (configuration != null) {
            configuration2.setTo(configuration);
        }
        configuration2.uiMode = i3 | (configuration2.uiMode & (-49));
        if (fVar != null) {
            s.d(configuration2, fVar);
        }
        return configuration2;
    }

    public final void A(int i2) {
        this.f2219Z = (1 << i2) | this.f2219Z;
        if (this.f2218Y) {
            return;
        }
        View decorView = this.f2228l.getDecorView();
        o oVar = this.f2220a0;
        WeakHashMap weakHashMap = J.f401a;
        decorView.postOnAnimation(oVar);
        this.f2218Y = true;
    }

    public final int B(Context context, int i2) {
        if (i2 == -100) {
            return -1;
        }
        if (i2 != -1) {
            if (i2 == 0) {
                if (((UiModeManager) context.getApplicationContext().getSystemService("uimode")).getNightMode() == 0) {
                    return -1;
                }
                return x(context).f();
            }
            if (i2 != 1 && i2 != 2) {
                if (i2 != 3) {
                    throw new IllegalStateException("Unknown value set for night mode. Please use one of the MODE_NIGHT values from AppCompatDelegate.");
                }
                if (this.f2217X == null) {
                    this.f2217X = new v(this, context);
                }
                return this.f2217X.f();
            }
        }
        return i2;
    }

    public final boolean C() {
        InterfaceC0135l0 interfaceC0135l0;
        Y0 y1;
        boolean z2 = this.f2207N;
        this.f2207N = false;
        y yVarY = y(0);
        if (yVarY.f2188m) {
            if (!z2) {
                r(yVarY, true);
            }
            return true;
        }
        a aVar = this.f2237u;
        if (aVar != null) {
            aVar.a();
            return true;
        }
        z();
        J j2 = this.f2231o;
        if (j2 == null || (interfaceC0135l0 = j2.f2104k) == null || (y1 = ((d1) interfaceC0135l0).f2703a.f1087L) == null || y1.b == null) {
            return false;
        }
        Y0 y2 = ((d1) interfaceC0135l0).f2703a.f1087L;
        o oVar = y2 == null ? null : y2.b;
        if (oVar != null) {
            oVar.collapseActionView();
        }
        return true;
    }

    /* JADX WARN: Code duplicated, block: B:100:0x01d1  */
    /* JADX WARN: Code duplicated, block: B:104:? A[RETURN, SYNTHETIC] */
    /* JADX WARN: Code restructure failed: missing block: B:87:0x0173, code lost:
    
        if (r3.f.getCount() > 0) goto L88;
     */
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final void D(p006e.y r18, android.view.KeyEvent r19) {
        /*
            Method dump skipped, instruction units count: 472
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: p006e.z.D(e.y, android.view.KeyEvent):void");
    }

    public final boolean E(y yVar, int i2, KeyEvent keyEvent) {
        m mVar;
        if (keyEvent.isSystem()) {
            return false;
        }
        if ((yVar.f2186k || F(yVar, keyEvent)) && (mVar = yVar.f2183h) != null) {
            return mVar.performShortcut(i2, keyEvent, 1);
        }
        return false;
    }

    public final boolean F(y yVar, KeyEvent keyEvent) {
        InterfaceC0133k0 interfaceC0133k0;
        InterfaceC0133k0 interfaceC0133k1;
        Resources.Theme themeNewTheme;
        InterfaceC0133k0 interfaceC0133k2;
        InterfaceC0133k0 interfaceC0133k3;
        if (this.f2210Q) {
            return false;
        }
        if (yVar.f2186k) {
            return true;
        }
        y yVar2 = this.f2206M;
        if (yVar2 != null && yVar2 != yVar) {
            r(yVar2, false);
        }
        Window.Callback callback = this.f2228l.getCallback();
        int i2 = yVar.f2179a;
        if (callback != null) {
            yVar.g = callback.onCreatePanelView(i2);
        }
        boolean z2 = i2 == 0 || i2 == 108;
        if (z2 && (interfaceC0133k3 = this.f2234r) != null) {
            ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) interfaceC0133k3;
            actionBarOverlayLayout.k();
            ((d1) actionBarOverlayLayout.f1037e).f2711l = true;
        }
        if (yVar.g == null) {
            m mVar = yVar.f2183h;
            if (mVar == null || yVar.f2190o) {
                if (mVar == null) {
                    Context context = this.f2227k;
                    if ((i2 == 0 || i2 == 108) && this.f2234r != null) {
                        TypedValue typedValue = new TypedValue();
                        Resources.Theme theme = context.getTheme();
                        theme.resolveAttribute(com.fortid.cryptowallet.R.attr.actionBarTheme, typedValue, true);
                        if (typedValue.resourceId != 0) {
                            themeNewTheme = context.getResources().newTheme();
                            themeNewTheme.setTo(theme);
                            themeNewTheme.applyStyle(typedValue.resourceId, true);
                            themeNewTheme.resolveAttribute(com.fortid.cryptowallet.R.attr.actionBarWidgetTheme, typedValue, true);
                        } else {
                            theme.resolveAttribute(com.fortid.cryptowallet.R.attr.actionBarWidgetTheme, typedValue, true);
                            themeNewTheme = null;
                        }
                        if (typedValue.resourceId != 0) {
                            if (themeNewTheme == null) {
                                themeNewTheme = context.getResources().newTheme();
                                themeNewTheme.setTo(theme);
                            }
                            themeNewTheme.applyStyle(typedValue.resourceId, true);
                        }
                        if (themeNewTheme != null) {
                            c cVar = new c(context, 0);
                            cVar.getTheme().setTo(themeNewTheme);
                            context = cVar;
                        }
                    }
                    m mVar2 = new m(context);
                    mVar2.f2512e = this;
                    m mVar3 = yVar.f2183h;
                    if (mVar2 != mVar3) {
                        if (mVar3 != null) {
                            mVar3.r(yVar.f2184i);
                        }
                        yVar.f2183h = mVar2;
                        i iVar = yVar.f2184i;
                        if (iVar != null) {
                            mVar2.b(iVar, mVar2.f2509a);
                        }
                    }
                    if (yVar.f2183h == null) {
                        return false;
                    }
                }
                if (z2 && (interfaceC0133k1 = this.f2234r) != null) {
                    if (this.f2235s == null) {
                        this.f2235s = new p(this, 2);
                    }
                    ((ActionBarOverlayLayout) interfaceC0133k1).l(yVar.f2183h, this.f2235s);
                }
                yVar.f2183h.w();
                if (!callback.onCreatePanelMenu(i2, yVar.f2183h)) {
                    m mVar4 = yVar.f2183h;
                    if (mVar4 != null) {
                        if (mVar4 != null) {
                            mVar4.r(yVar.f2184i);
                        }
                        yVar.f2183h = null;
                    }
                    if (z2 && (interfaceC0133k0 = this.f2234r) != null) {
                        ((ActionBarOverlayLayout) interfaceC0133k0).l(null, this.f2235s);
                    }
                    return false;
                }
                yVar.f2190o = false;
            }
            yVar.f2183h.w();
            Bundle bundle = yVar.f2191p;
            if (bundle != null) {
                yVar.f2183h.s(bundle);
                yVar.f2191p = null;
            }
            if (!callback.onPreparePanel(0, yVar.g, yVar.f2183h)) {
                if (z2 && (interfaceC0133k2 = this.f2234r) != null) {
                    ((ActionBarOverlayLayout) interfaceC0133k2).l(null, this.f2235s);
                }
                yVar.f2183h.v();
                return false;
            }
            yVar.f2183h.setQwertyMode(KeyCharacterMap.load(keyEvent != null ? keyEvent.getDeviceId() : -1).getKeyboardType() != 1);
            yVar.f2183h.v();
        }
        yVar.f2186k = true;
        yVar.f2187l = false;
        this.f2206M = yVar;
        return true;
    }

    public final void G() {
        if (this.f2242z) {
            throw new AndroidRuntimeException("Window feature must be requested before adding content");
        }
    }

    public final void H() {
        OnBackInvokedCallback onBackInvokedCallback;
        if (Build.VERSION.SDK_INT >= 33) {
            boolean z2 = false;
            if (this.f2225f0 != null && (y(0).f2188m || this.f2237u != null)) {
                z2 = true;
            }
            if (z2 && this.g0 == null) {
                this.g0 = t.b(this.f2225f0, this);
            } else {
                if (z2 || (onBackInvokedCallback = this.g0) == null) {
                    return;
                }
                t.c(this.f2225f0, onBackInvokedCallback);
                this.g0 = null;
            }
        }
    }

    @Override // p006e.n
    public final void a() {
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(this.f2227k);
        if (layoutInflaterFrom.getFactory() == null) {
            layoutInflaterFrom.setFactory2(this);
        } else {
            if (layoutInflaterFrom.getFactory2() instanceof z) {
                return;
            }
            Log.i("AppCompatDelegate", "The Activity's LayoutInflater already has a Factory installed so we can not install AppCompat's");
        }
    }

    @Override // p006e.n
    public final void c() {
        String strC;
        this.f2208O = true;
        l(false, true);
        w();
        Object obj = this.f2226j;
        if (obj instanceof Activity) {
            try {
                Activity activity = (Activity) obj;
                try {
                    strC = p043z.c.c(activity, activity.getComponentName());
                } catch (PackageManager.NameNotFoundException e2) {
                    throw new IllegalArgumentException(e2);
                }
            } catch (IllegalArgumentException unused) {
                strC = null;
            }
            if (strC != null) {
                J j2 = this.f2231o;
                if (j2 == null) {
                    this.f2221b0 = true;
                } else {
                    j2.c0(true);
                }
            }
            synchronized (n.f2165h) {
                n.e(this);
                n.g.add(new WeakReference(this));
            }
        }
        this.f2211R = new Configuration(this.f2227k.getResources().getConfiguration());
        this.f2209P = true;
    }

    /* JADX WARN: Code duplicated, block: B:22:0x004d  */
    @Override // p006e.n
    public final void d() {
        if (this.f2226j instanceof Activity) {
            synchronized (n.f2165h) {
                n.e(this);
            }
        }
        if (this.f2218Y) {
            this.f2228l.getDecorView().removeCallbacks(this.f2220a0);
        }
        this.f2210Q = true;
        if (this.f2212S != -100) {
            Object obj = this.f2226j;
            if ((obj instanceof Activity) && ((Activity) obj).isChangingConfigurations()) {
                f2192h0.put(this.f2226j.getClass().getName(), Integer.valueOf(this.f2212S));
            } else {
                f2192h0.remove(this.f2226j.getClass().getName());
            }
        } else {
            f2192h0.remove(this.f2226j.getClass().getName());
        }
        v vVar = this.f2216W;
        if (vVar != null) {
            vVar.c();
        }
        v vVar2 = this.f2217X;
        if (vVar2 != null) {
            vVar2.c();
        }
    }

    @Override // p006e.n
    public final boolean f(int i2) {
        if (i2 == 8) {
            Log.i("AppCompatDelegate", "You should now use the AppCompatDelegate.FEATURE_SUPPORT_ACTION_BAR id when requesting this feature.");
            i2 = 108;
        } else if (i2 == 9) {
            Log.i("AppCompatDelegate", "You should now use the AppCompatDelegate.FEATURE_SUPPORT_ACTION_BAR_OVERLAY id when requesting this feature.");
            i2 = 109;
        }
        if (this.f2203J && i2 == 108) {
            return false;
        }
        if (this.F && i2 == 1) {
            this.F = false;
        }
        if (i2 == 1) {
            G();
            this.f2203J = true;
            return true;
        }
        if (i2 == 2) {
            G();
            this.f2198D = true;
            return true;
        }
        if (i2 == 5) {
            G();
            this.f2199E = true;
            return true;
        }
        if (i2 == 10) {
            G();
            this.f2201H = true;
            return true;
        }
        if (i2 == 108) {
            G();
            this.F = true;
            return true;
        }
        if (i2 != 109) {
            return this.f2228l.requestFeature(i2);
        }
        G();
        this.f2200G = true;
        return true;
    }

    /* JADX WARN: Code restructure failed: missing block: B:19:0x0048, code lost:
    
        if (r6.h() != false) goto L20;
     */
    @Override // p011i.k
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final void g(p011i.m r6) {
        /*
            Method dump skipped, instruction units count: 246
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: p006e.z.g(i.m):void");
    }

    @Override // p006e.n
    public final void h(int i2) {
        v();
        ViewGroup viewGroup = (ViewGroup) this.f2195A.findViewById(R.id.content);
        viewGroup.removeAllViews();
        LayoutInflater.from(this.f2227k).inflate(i2, viewGroup);
        this.f2229m.a(this.f2228l.getCallback());
    }

    @Override // p006e.n
    public final void i(View view) {
        v();
        ViewGroup viewGroup = (ViewGroup) this.f2195A.findViewById(R.id.content);
        viewGroup.removeAllViews();
        viewGroup.addView(view);
        this.f2229m.a(this.f2228l.getCallback());
    }

    @Override // p006e.n
    public final void j(View view, ViewGroup.LayoutParams layoutParams) {
        v();
        ViewGroup viewGroup = (ViewGroup) this.f2195A.findViewById(R.id.content);
        viewGroup.removeAllViews();
        viewGroup.addView(view, layoutParams);
        this.f2229m.a(this.f2228l.getCallback());
    }

    @Override // p006e.n
    public final void k(CharSequence charSequence) {
        this.f2233q = charSequence;
        InterfaceC0133k0 interfaceC0133k0 = this.f2234r;
        if (interfaceC0133k0 != null) {
            interfaceC0133k0.setWindowTitle(charSequence);
            return;
        }
        J j2 = this.f2231o;
        if (j2 == null) {
            TextView textView = this.f2196B;
            if (textView != null) {
                textView.setText(charSequence);
                return;
            }
            return;
        }
        d1 d1Var = (d1) j2.f2104k;
        if (d1Var.g) {
            return;
        }
        d1Var.f2707h = charSequence;
        if ((d1Var.b & 8) != 0) {
            Toolbar toolbar = d1Var.f2703a;
            toolbar.setTitle(charSequence);
            if (d1Var.g) {
                J.m(toolbar.getRootView(), charSequence);
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:71:0x00f9  */
    /* JADX WARN: Multi-variable type inference failed */
    public final boolean l(boolean z2, boolean z3) {
        int i2;
        boolean z4;
        if (this.f2210Q) {
            return false;
        }
        int i3 = this.f2212S;
        if (i3 == -100) {
            i3 = n.b;
        }
        Context context = this.f2227k;
        int iB = B(context, i3);
        int i4 = Build.VERSION.SDK_INT;
        f fVarN = i4 < 33 ? n(context) : null;
        if (!z3 && fVarN != null) {
            fVarN = s.b(context.getResources().getConfiguration());
        }
        Configuration configurationS = s(context, iB, fVarN, null, false);
        boolean z5 = this.f2215V;
        Object obj = this.f2226j;
        boolean z6 = true;
        if (z5 || !(obj instanceof Activity)) {
            this.f2215V = true;
            i2 = this.f2214U;
        } else {
            PackageManager packageManager = context.getPackageManager();
            if (packageManager == null) {
                i2 = 0;
            } else {
                try {
                    ActivityInfo activityInfo = packageManager.getActivityInfo(new ComponentName(context, obj.getClass()), i4 >= 29 ? 269221888 : 786432);
                    if (activityInfo != null) {
                        this.f2214U = activityInfo.configChanges;
                    }
                } catch (PackageManager.NameNotFoundException e2) {
                    Log.d("AppCompatDelegate", "Exception while getting ActivityInfo", e2);
                    this.f2214U = 0;
                }
                this.f2215V = true;
                i2 = this.f2214U;
            }
        }
        Configuration configuration = this.f2211R;
        if (configuration == null) {
            configuration = context.getResources().getConfiguration();
        }
        int i5 = configuration.uiMode & 48;
        int i6 = configurationS.uiMode & 48;
        f fVarB = s.b(configuration);
        f fVarB2 = fVarN == null ? null : s.b(configurationS);
        int i7 = i5 != i6 ? 512 : 0;
        if (fVarB2 != null && !fVarB.equals(fVarB2)) {
            i7 |= 8196;
        }
        if (((~i2) & i7) != 0 && z2 && this.f2208O && ((f2194j0 || this.f2209P) && (obj instanceof Activity))) {
            Activity activity = (Activity) obj;
            if (activity.isChild()) {
                z4 = false;
            } else {
                int i8 = Build.VERSION.SDK_INT;
                if (i8 >= 31 && (i7 & 8192) != 0) {
                    activity.getWindow().getDecorView().setLayoutDirection(configurationS.getLayoutDirection());
                }
                if (i8 >= 28) {
                    activity.recreate();
                } else {
                    new Handler(activity.getMainLooper()).post(new G0.f(12, activity));
                }
                z4 = true;
            }
        } else {
            z4 = false;
        }
        if (z4 || i7 == 0) {
            z6 = z4;
        } else {
            boolean z7 = (i7 & i2) == i7;
            Resources resources = context.getResources();
            Configuration configuration2 = new Configuration(resources.getConfiguration());
            configuration2.uiMode = (resources.getConfiguration().uiMode & (-49)) | i6;
            if (fVarB2 != null) {
                s.d(configuration2, fVarB2);
            }
            resources.updateConfiguration(configuration2, null);
            int i9 = this.f2213T;
            if (i9 != 0) {
                context.setTheme(i9);
                context.getTheme().applyStyle(this.f2213T, true);
            }
            if (z7 && (obj instanceof Activity)) {
                Activity activity2 = (Activity) obj;
                if (activity2 instanceof r) {
                    if (((r) activity2).d().f1478c.compareTo(EnumC0089m.f1471i) >= 0) {
                        activity2.onConfigurationChanged(configuration2);
                    }
                } else if (this.f2209P && !this.f2210Q) {
                    activity2.onConfigurationChanged(configuration2);
                }
            }
        }
        if (z6 && (obj instanceof AbstractActivityC0104h)) {
            if ((i7 & 512) != 0) {
            }
            if ((i7 & 4) != 0) {
            }
        }
        if (fVarB2 != null) {
            s.c(s.b(context.getResources().getConfiguration()));
        }
        if (i3 == 0) {
            x(context).i();
        } else {
            v vVar = this.f2216W;
            if (vVar != null) {
                vVar.c();
            }
        }
        if (i3 == 3) {
            if (this.f2217X == null) {
                this.f2217X = new v(this, context);
            }
            this.f2217X.i();
        } else {
            v vVar2 = this.f2217X;
            if (vVar2 != null) {
                vVar2.c();
            }
        }
        return z6;
    }

    /* JADX WARN: Code duplicated, block: B:34:0x0074  */
    public final void m(Window window) {
        Drawable drawableD;
        OnBackInvokedDispatcher onBackInvokedDispatcher;
        OnBackInvokedCallback onBackInvokedCallback;
        int resourceId;
        if (this.f2228l != null) {
            throw new IllegalStateException("AppCompat has already installed itself into the Window");
        }
        Window.Callback callback = window.getCallback();
        if (callback instanceof u) {
            throw new IllegalStateException("AppCompat has already installed itself into the Window");
        }
        u uVar = new u(this, callback);
        this.f2229m = uVar;
        window.setCallback(uVar);
        int[] iArr = f2193i0;
        Context context = this.f2227k;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes((AttributeSet) null, iArr);
        if (!typedArrayObtainStyledAttributes.hasValue(0) || (resourceId = typedArrayObtainStyledAttributes.getResourceId(0, 0)) == 0) {
            drawableD = null;
        } else {
            C0151u c0151uA = C0151u.a();
            synchronized (c0151uA) {
                drawableD = c0151uA.f2794a.d(context, resourceId, true);
            }
        }
        if (drawableD != null) {
            window.setBackgroundDrawable(drawableD);
        }
        typedArrayObtainStyledAttributes.recycle();
        this.f2228l = window;
        if (Build.VERSION.SDK_INT < 33 || (onBackInvokedDispatcher = this.f2225f0) != null) {
            return;
        }
        if (onBackInvokedDispatcher != null && (onBackInvokedCallback = this.g0) != null) {
            t.c(onBackInvokedDispatcher, onBackInvokedCallback);
            this.g0 = null;
        }
        Object obj = this.f2226j;
        if (obj instanceof Activity) {
            Activity activity = (Activity) obj;
            if (activity.getWindow() != null) {
                this.f2225f0 = t.a(activity);
            } else {
                this.f2225f0 = null;
            }
        } else {
            this.f2225f0 = null;
        }
        H();
    }

    /* JADX WARN: Code duplicated, block: B:20:0x002a  */
    @Override // p011i.k
    public final boolean o(m mVar, MenuItem menuItem) {
        y yVar;
        Window.Callback callback = this.f2228l.getCallback();
        if (callback != null && !this.f2210Q) {
            m mVarK = mVar.k();
            y[] yVarArr = this.f2205L;
            int length = yVarArr != null ? yVarArr.length : 0;
            for (int i2 = 0; i2 < length; i2++) {
                yVar = yVarArr[i2];
                if (yVar != null && yVar.f2183h == mVarK) {
                    if (yVar != null) {
                        return callback.onMenuItemSelected(yVar.f2179a, menuItem);
                    }
                }
            }
            yVar = null;
            if (yVar != null) {
                return callback.onMenuItemSelected(yVar.f2179a, menuItem);
            }
        }
        return false;
    }

    /* JADX WARN: Failed to calculate best type for var: r0v1 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r0v1 ??, new type: e.C
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.calculateFromBounds(FixTypesVisitor.java:159)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.setBestType(FixTypesVisitor.java:136)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.deduceType(FixTypesVisitor.java:241)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryDeduceTypes(FixTypesVisitor.java:224)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 6 more
     */
    /* JADX WARN: Failed to calculate best type for var: r0v1 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r0v1 ??, new type: e.C
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r0v7 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r0v7 ??, new type: android.content.res.TypedArray
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r0v9 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r0v9 ??, new type: android.content.res.TypedArray
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r10v4 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r10v4 ??, new type: android.content.Context
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r20v0 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r20v0 ??, new type: android.content.Context
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to set immutable type for var: r20v0 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r20v0 ??, new type: android.content.Context
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.applyWithWiderIgnSame(TypeUpdate.java:73)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setImmutableType(TypeInferenceVisitor.java:111)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$1(TypeInferenceVisitor.java:102)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:102)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 6 more
     */
    /* JADX WARN: Type inference fix 'apply assigned field type' failed
    java.lang.UnsupportedOperationException: ArgType.getObject(), call class: class jadx.core.dex.instructions.args.ArgType$UnknownArg
    	at jadx.core.dex.instructions.args.ArgType.getObject(ArgType.java:596)
    	at jadx.core.dex.attributes.nodes.ClassTypeVarsAttr.getTypeVarsMapFor(ClassTypeVarsAttr.java:35)
    	at jadx.core.dex.nodes.utils.TypeUtils.replaceClassGenerics(TypeUtils.java:177)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.insertExplicitUseCast(FixTypesVisitor.java:397)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryFieldTypeWithNewCasts(FixTypesVisitor.java:359)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.applyFieldType(FixTypesVisitor.java:309)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
     */
    /*  JADX ERROR: Types fix failed
        jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r10v3 ??, new type: android.content.Context
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.applyWithWiderAllow(TypeUpdate.java:66)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryWiderObjects(FixTypesVisitor.java:795)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.deduceType(FixTypesVisitor.java:249)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryDeduceTypes(FixTypesVisitor.java:224)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
        Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
        	... 5 more
        */
    @Override // android.view.LayoutInflater.Factory2
    public final android.view.View onCreateView(android.view.View r18, java.lang.String r19, android.content.Context r20, android.util.AttributeSet r21) {
        /*
            Method dump skipped, instruction units count: 744
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: p006e.z.onCreateView(android.view.View, java.lang.String, android.content.Context, android.util.AttributeSet):android.view.View");
    }

    public final void p(int i2, y yVar, m mVar) {
        if (mVar == null) {
            if (yVar == null && i2 >= 0) {
                y[] yVarArr = this.f2205L;
                if (i2 < yVarArr.length) {
                    yVar = yVarArr[i2];
                }
            }
            if (yVar != null) {
                mVar = yVar.f2183h;
            }
        }
        if ((yVar == null || yVar.f2188m) && !this.f2210Q) {
            u uVar = this.f2229m;
            Window.Callback callback = this.f2228l.getCallback();
            uVar.getClass();
            try {
                uVar.f2172d = true;
                callback.onPanelClosed(i2, mVar);
            } finally {
                uVar.f2172d = false;
            }
        }
    }

    public final void q(m mVar) {
        C0132k c0132k;
        if (this.f2204K) {
            return;
        }
        this.f2204K = true;
        ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) this.f2234r;
        actionBarOverlayLayout.k();
        ActionMenuView actionMenuView = ((d1) actionBarOverlayLayout.f1037e).f2703a.f1093a;
        if (actionMenuView != null && (c0132k = actionMenuView.f1061t) != null) {
            c0132k.e();
            C0124g c0124g = c0132k.f2751t;
            if (c0124g != null && c0124g.b()) {
                c0124g.f2572i.dismiss();
            }
        }
        Window.Callback callback = this.f2228l.getCallback();
        if (callback != null && !this.f2210Q) {
            callback.onPanelClosed(108, mVar);
        }
        this.f2204K = false;
    }

    public final void r(y yVar, boolean z2) {
        x xVar;
        InterfaceC0133k0 interfaceC0133k0;
        C0132k c0132k;
        if (z2 && yVar.f2179a == 0 && (interfaceC0133k0 = this.f2234r) != null) {
            ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) interfaceC0133k0;
            actionBarOverlayLayout.k();
            ActionMenuView actionMenuView = ((d1) actionBarOverlayLayout.f1037e).f2703a.f1093a;
            if (actionMenuView != null && (c0132k = actionMenuView.f1061t) != null && c0132k.h()) {
                q(yVar.f2183h);
                return;
            }
        }
        WindowManager windowManager = (WindowManager) this.f2227k.getSystemService("window");
        if (windowManager != null && yVar.f2188m && (xVar = yVar.f2182e) != null) {
            windowManager.removeView(xVar);
            if (z2) {
                p(yVar.f2179a, yVar, null);
            }
        }
        yVar.f2186k = false;
        yVar.f2187l = false;
        yVar.f2188m = false;
        yVar.f = null;
        yVar.f2189n = true;
        if (this.f2206M == yVar) {
            this.f2206M = null;
        }
        if (yVar.f2179a == 0) {
            H();
        }
    }

    /* JADX WARN: Code duplicated, block: B:77:0x0104  */
    /* JADX WARN: Code duplicated, block: B:90:0x0122  */
    public final boolean t(KeyEvent keyEvent) {
        View decorView;
        boolean z2;
        boolean z3;
        boolean zF;
        ActionMenuView actionMenuView;
        C0132k c0132k;
        C0132k c0132k2;
        C0132k c0132k3;
        Object obj = this.f2226j;
        if (((obj instanceof InterfaceC0017i) || (obj instanceof DialogInterfaceC0102f)) && (decorView = this.f2228l.getDecorView()) != null && A.a.A(decorView, keyEvent)) {
            return true;
        }
        if (keyEvent.getKeyCode() == 82) {
            u uVar = this.f2229m;
            Window.Callback callback = this.f2228l.getCallback();
            uVar.getClass();
            try {
                uVar.f2171c = true;
                boolean zDispatchKeyEvent = callback.dispatchKeyEvent(keyEvent);
                uVar.f2171c = false;
                if (zDispatchKeyEvent) {
                    return true;
                }
            } catch (Throwable th) {
                uVar.f2171c = false;
                throw th;
            }
        }
        int keyCode = keyEvent.getKeyCode();
        if (keyEvent.getAction() == 0) {
            if (keyCode == 4) {
                this.f2207N = (keyEvent.getFlags() & 128) != 0;
            } else if (keyCode == 82) {
                if (keyEvent.getRepeatCount() != 0) {
                    return true;
                }
                y yVarY = y(0);
                if (yVarY.f2188m) {
                    return true;
                }
                F(yVarY, keyEvent);
                return true;
            }
        } else if (keyCode != 4) {
            if (keyCode == 82) {
                if (this.f2237u != null) {
                    return true;
                }
                y yVarY2 = y(0);
                InterfaceC0133k0 interfaceC0133k0 = this.f2234r;
                Context context = this.f2227k;
                if (interfaceC0133k0 != null) {
                    ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) interfaceC0133k0;
                    actionBarOverlayLayout.k();
                    Toolbar toolbar = ((d1) actionBarOverlayLayout.f1037e).f2703a;
                    if (toolbar.getVisibility() != 0 || (actionMenuView = toolbar.f1093a) == null || !actionMenuView.f1060s || ViewConfiguration.get(context).hasPermanentMenuKey()) {
                        z2 = yVarY2.f2188m;
                        if (!z2 || yVarY2.f2187l) {
                            r(yVarY2, true);
                            z3 = z2;
                        } else {
                            if (yVarY2.f2186k) {
                                if (yVarY2.f2190o) {
                                    yVarY2.f2186k = false;
                                    zF = F(yVarY2, keyEvent);
                                } else {
                                    zF = true;
                                }
                                if (zF) {
                                    D(yVarY2, keyEvent);
                                    z3 = true;
                                }
                            }
                            z3 = false;
                        }
                    } else {
                        ActionBarOverlayLayout actionBarOverlayLayout2 = (ActionBarOverlayLayout) this.f2234r;
                        actionBarOverlayLayout2.k();
                        ActionMenuView actionMenuView2 = ((d1) actionBarOverlayLayout2.f1037e).f2703a.f1093a;
                        if (actionMenuView2 == null || (c0132k2 = actionMenuView2.f1061t) == null || !c0132k2.h()) {
                            if (!this.f2210Q && F(yVarY2, keyEvent)) {
                                ActionBarOverlayLayout actionBarOverlayLayout3 = (ActionBarOverlayLayout) this.f2234r;
                                actionBarOverlayLayout3.k();
                                ActionMenuView actionMenuView3 = ((d1) actionBarOverlayLayout3.f1037e).f2703a.f1093a;
                                if (actionMenuView3 != null && (c0132k = actionMenuView3.f1061t) != null && c0132k.l()) {
                                    z3 = true;
                                }
                            }
                            z3 = false;
                        } else {
                            ActionBarOverlayLayout actionBarOverlayLayout4 = (ActionBarOverlayLayout) this.f2234r;
                            actionBarOverlayLayout4.k();
                            ActionMenuView actionMenuView4 = ((d1) actionBarOverlayLayout4.f1037e).f2703a.f1093a;
                            if (actionMenuView4 == null || (c0132k3 = actionMenuView4.f1061t) == null || !c0132k3.e()) {
                                z3 = false;
                            } else {
                                z3 = true;
                            }
                        }
                    }
                } else {
                    z2 = yVarY2.f2188m;
                    if (z2) {
                    }
                    r(yVarY2, true);
                    z3 = z2;
                }
                if (!z3) {
                    return true;
                }
                AudioManager audioManager = (AudioManager) context.getApplicationContext().getSystemService("audio");
                if (audioManager != null) {
                    audioManager.playSoundEffect(0);
                    return true;
                }
                Log.w("AppCompatDelegate", "Couldn't get audio manager");
                return true;
            }
        } else if (C()) {
            return true;
        }
        return false;
    }

    public final void u(int i2) {
        y yVarY = y(i2);
        if (yVarY.f2183h != null) {
            Bundle bundle = new Bundle();
            yVarY.f2183h.t(bundle);
            if (bundle.size() > 0) {
                yVarY.f2191p = bundle;
            }
            yVarY.f2183h.w();
            yVarY.f2183h.clear();
        }
        yVarY.f2190o = true;
        yVarY.f2189n = true;
        if ((i2 == 108 || i2 == 0) && this.f2234r != null) {
            y yVarY2 = y(0);
            yVarY2.f2186k = false;
            F(yVarY2, null);
        }
    }

    public final void v() {
        ViewGroup viewGroup;
        int i2 = 1;
        int i3 = 0;
        if (this.f2242z) {
            return;
        }
        int[] iArr = p004d.a.f1983j;
        Context context = this.f2227k;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(iArr);
        if (!typedArrayObtainStyledAttributes.hasValue(117)) {
            typedArrayObtainStyledAttributes.recycle();
            throw new IllegalStateException("You need to use a Theme.AppCompat theme (or descendant) with this activity.");
        }
        if (typedArrayObtainStyledAttributes.getBoolean(126, false)) {
            f(1);
        } else if (typedArrayObtainStyledAttributes.getBoolean(117, false)) {
            f(108);
        }
        if (typedArrayObtainStyledAttributes.getBoolean(118, false)) {
            f(109);
        }
        if (typedArrayObtainStyledAttributes.getBoolean(119, false)) {
            f(10);
        }
        this.f2202I = typedArrayObtainStyledAttributes.getBoolean(0, false);
        typedArrayObtainStyledAttributes.recycle();
        w();
        this.f2228l.getDecorView();
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(context);
        if (this.f2203J) {
            viewGroup = this.f2201H ? (ViewGroup) layoutInflaterFrom.inflate(com.fortid.cryptowallet.R.layout.abc_screen_simple_overlay_action_mode, (ViewGroup) null) : (ViewGroup) layoutInflaterFrom.inflate(com.fortid.cryptowallet.R.layout.abc_screen_simple, (ViewGroup) null);
        } else if (this.f2202I) {
            viewGroup = (ViewGroup) layoutInflaterFrom.inflate(com.fortid.cryptowallet.R.layout.abc_dialog_title_material, (ViewGroup) null);
            this.f2200G = false;
            this.F = false;
        } else if (this.F) {
            TypedValue typedValue = new TypedValue();
            context.getTheme().resolveAttribute(com.fortid.cryptowallet.R.attr.actionBarTheme, typedValue, true);
            viewGroup = (ViewGroup) LayoutInflater.from(typedValue.resourceId != 0 ? new c(context, typedValue.resourceId) : context).inflate(com.fortid.cryptowallet.R.layout.abc_screen_toolbar, (ViewGroup) null);
            InterfaceC0133k0 interfaceC0133k0 = (InterfaceC0133k0) viewGroup.findViewById(com.fortid.cryptowallet.R.id.decor_content_parent);
            this.f2234r = interfaceC0133k0;
            interfaceC0133k0.setWindowCallback(this.f2228l.getCallback());
            if (this.f2200G) {
                ((ActionBarOverlayLayout) this.f2234r).j(109);
            }
            if (this.f2198D) {
                ((ActionBarOverlayLayout) this.f2234r).j(2);
            }
            if (this.f2199E) {
                ((ActionBarOverlayLayout) this.f2234r).j(5);
            }
        } else {
            viewGroup = null;
        }
        if (viewGroup == null) {
            throw new IllegalArgumentException("AppCompat does not support the current theme features: { windowActionBar: " + this.F + ", windowActionBarOverlay: " + this.f2200G + ", android:windowIsFloating: " + this.f2202I + ", windowActionModeOverlay: " + this.f2201H + ", windowNoTitle: " + this.f2203J + " }");
        }
        p pVar = new p(this, i3);
        WeakHashMap weakHashMap = J.f401a;
        B.l(viewGroup, pVar);
        if (this.f2234r == null) {
            this.f2196B = (TextView) viewGroup.findViewById(com.fortid.cryptowallet.R.id.title);
        }
        boolean z2 = i1.f2732a;
        try {
            Method method = viewGroup.getClass().getMethod("makeOptionalFitsSystemWindows", null);
            if (!method.isAccessible()) {
                method.setAccessible(true);
            }
            method.invoke(viewGroup, null);
        } catch (IllegalAccessException e2) {
            Log.d("ViewUtils", "Could not invoke makeOptionalFitsSystemWindows", e2);
        } catch (NoSuchMethodException unused) {
            Log.d("ViewUtils", "Could not find method makeOptionalFitsSystemWindows. Oh well...");
        } catch (InvocationTargetException e3) {
            Log.d("ViewUtils", "Could not invoke makeOptionalFitsSystemWindows", e3);
        }
        ContentFrameLayout contentFrameLayout = (ContentFrameLayout) viewGroup.findViewById(com.fortid.cryptowallet.R.id.action_bar_activity_content);
        ViewGroup viewGroup2 = (ViewGroup) this.f2228l.findViewById(R.id.content);
        if (viewGroup2 != null) {
            while (viewGroup2.getChildCount() > 0) {
                View childAt = viewGroup2.getChildAt(0);
                viewGroup2.removeViewAt(0);
                contentFrameLayout.addView(childAt);
            }
            viewGroup2.setId(-1);
            contentFrameLayout.setId(R.id.content);
            if (viewGroup2 instanceof FrameLayout) {
                ((FrameLayout) viewGroup2).setForeground(null);
            }
        }
        this.f2228l.setContentView(viewGroup);
        contentFrameLayout.setAttachListener(new p(this, i2));
        this.f2195A = viewGroup;
        Object obj = this.f2226j;
        CharSequence title = obj instanceof Activity ? ((Activity) obj).getTitle() : this.f2233q;
        if (!TextUtils.isEmpty(title)) {
            InterfaceC0133k0 interfaceC0133k1 = this.f2234r;
            if (interfaceC0133k1 != null) {
                interfaceC0133k1.setWindowTitle(title);
            } else {
                J j2 = this.f2231o;
                if (j2 != null) {
                    d1 d1Var = (d1) j2.f2104k;
                    if (!d1Var.g) {
                        d1Var.f2707h = title;
                        if ((d1Var.b & 8) != 0) {
                            Toolbar toolbar = d1Var.f2703a;
                            toolbar.setTitle(title);
                            if (d1Var.g) {
                                J.m(toolbar.getRootView(), title);
                            }
                        }
                    }
                } else {
                    TextView textView = this.f2196B;
                    if (textView != null) {
                        textView.setText(title);
                    }
                }
            }
        }
        ContentFrameLayout contentFrameLayout2 = (ContentFrameLayout) this.f2195A.findViewById(R.id.content);
        View decorView = this.f2228l.getDecorView();
        contentFrameLayout2.g.set(decorView.getPaddingLeft(), decorView.getPaddingTop(), decorView.getPaddingRight(), decorView.getPaddingBottom());
        if (contentFrameLayout2.isLaidOut()) {
            contentFrameLayout2.requestLayout();
        }
        TypedArray typedArrayObtainStyledAttributes2 = context.obtainStyledAttributes(iArr);
        typedArrayObtainStyledAttributes2.getValue(124, contentFrameLayout2.getMinWidthMajor());
        typedArrayObtainStyledAttributes2.getValue(125, contentFrameLayout2.getMinWidthMinor());
        if (typedArrayObtainStyledAttributes2.hasValue(122)) {
            typedArrayObtainStyledAttributes2.getValue(122, contentFrameLayout2.getFixedWidthMajor());
        }
        if (typedArrayObtainStyledAttributes2.hasValue(123)) {
            typedArrayObtainStyledAttributes2.getValue(123, contentFrameLayout2.getFixedWidthMinor());
        }
        if (typedArrayObtainStyledAttributes2.hasValue(120)) {
            typedArrayObtainStyledAttributes2.getValue(120, contentFrameLayout2.getFixedHeightMajor());
        }
        if (typedArrayObtainStyledAttributes2.hasValue(121)) {
            typedArrayObtainStyledAttributes2.getValue(121, contentFrameLayout2.getFixedHeightMinor());
        }
        typedArrayObtainStyledAttributes2.recycle();
        contentFrameLayout2.requestLayout();
        this.f2242z = true;
        y yVarY = y(0);
        if (this.f2210Q || yVarY.f2183h != null) {
            return;
        }
        A(108);
    }

    public final void w() {
        if (this.f2228l == null) {
            Object obj = this.f2226j;
            if (obj instanceof Activity) {
                m(((Activity) obj).getWindow());
            }
        }
        if (this.f2228l == null) {
            throw new IllegalStateException("We have not been given a Window");
        }
    }

    public final AbstractC0065g x(Context context) {
        if (this.f2216W == null) {
            if (C0018j.f458e == null) {
                Context applicationContext = context.getApplicationContext();
                C0018j.f458e = new C0018j(applicationContext, (LocationManager) applicationContext.getSystemService("location"));
            }
            this.f2216W = new v(this, C0018j.f458e);
        }
        return this.f2216W;
    }

    public final y y(int i2) {
        y[] yVarArr = this.f2205L;
        if (yVarArr == null || yVarArr.length <= i2) {
            y[] yVarArr2 = new y[i2 + 1];
            if (yVarArr != null) {
                System.arraycopy(yVarArr, 0, yVarArr2, 0, yVarArr.length);
            }
            this.f2205L = yVarArr2;
            yVarArr = yVarArr2;
        }
        y yVar = yVarArr[i2];
        if (yVar != null) {
            return yVar;
        }
        y yVar2 = new y();
        yVar2.f2179a = i2;
        yVar2.f2189n = false;
        yVarArr[i2] = yVar2;
        return yVar2;
    }

    public final void z() {
        v();
        if (this.F && this.f2231o == null) {
            Object obj = this.f2226j;
            if (obj instanceof Activity) {
                this.f2231o = new J((Activity) obj, this.f2200G);
            } else if (obj instanceof Dialog) {
                this.f2231o = new J((Dialog) obj);
            }
            J j2 = this.f2231o;
            if (j2 != null) {
                j2.c0(this.f2221b0);
            }
        }
    }

    @Override // android.view.LayoutInflater.Factory
    public final View onCreateView(String str, Context context, AttributeSet attributeSet) {
        return onCreateView(null, str, context, attributeSet);
    }
}
