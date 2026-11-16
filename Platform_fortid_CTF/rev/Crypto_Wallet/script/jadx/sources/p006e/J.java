package p006e;

import B.i;
import C.g;
import I0.C0008i;
import K.AbstractC0033z;
import K.B;
import K.K;
import P.e;
import android.R;
import android.app.Activity;
import android.app.Dialog;
import android.content.Context;
import android.content.res.TypedArray;
import android.util.TypedValue;
import android.view.ContextThemeWrapper;
import android.view.KeyEvent;
import android.view.View;
import android.view.animation.AccelerateInterpolator;
import android.view.animation.DecelerateInterpolator;
import androidx.appcompat.widget.ActionBarContainer;
import androidx.appcompat.widget.ActionBarContextView;
import androidx.appcompat.widget.ActionBarOverlayLayout;
import androidx.appcompat.widget.Toolbar;
import java.util.ArrayList;
import java.util.WeakHashMap;
import p004d.a;
import p009h.j;
import p013j.InterfaceC0118d;
import p013j.InterfaceC0135l0;
import p013j.d1;

/* JADX INFO: loaded from: classes.dex */
public final class J extends e implements InterfaceC0118d {

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public static final AccelerateInterpolator f2096E = new AccelerateInterpolator();
    public static final DecelerateInterpolator F = new DecelerateInterpolator();

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public boolean f2097A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final H f2098B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public final H f2099C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public final g f2100D;
    public Context g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Context f2101h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public ActionBarOverlayLayout f2102i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public ActionBarContainer f2103j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public InterfaceC0135l0 f2104k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public ActionBarContextView f2105l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final View f2106m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f2107n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public I f2108o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public I f2109p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public i f2110q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f2111r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final ArrayList f2112s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public int f2113t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f2114u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f2115v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public boolean f2116w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public boolean f2117x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public j f2118y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public boolean f2119z;

    public J(Activity activity, boolean z2) {
        new ArrayList();
        this.f2112s = new ArrayList();
        this.f2113t = 0;
        this.f2114u = true;
        this.f2117x = true;
        this.f2098B = new H(this, 0);
        this.f2099C = new H(this, 1);
        this.f2100D = new g(22, this);
        View decorView = activity.getWindow().getDecorView();
        b0(decorView);
        if (z2) {
            return;
        }
        this.f2106m = decorView.findViewById(R.id.content);
    }

    public final void Z(boolean z2) {
        K kI;
        K kI2;
        if (z2) {
            if (!this.f2116w) {
                this.f2116w = true;
                ActionBarOverlayLayout actionBarOverlayLayout = this.f2102i;
                if (actionBarOverlayLayout != null) {
                    actionBarOverlayLayout.setShowingForActionMode(true);
                }
                e0(false);
            }
        } else if (this.f2116w) {
            this.f2116w = false;
            ActionBarOverlayLayout actionBarOverlayLayout2 = this.f2102i;
            if (actionBarOverlayLayout2 != null) {
                actionBarOverlayLayout2.setShowingForActionMode(false);
            }
            e0(false);
        }
        if (!this.f2103j.isLaidOut()) {
            if (z2) {
                ((d1) this.f2104k).f2703a.setVisibility(4);
                this.f2105l.setVisibility(0);
                return;
            } else {
                ((d1) this.f2104k).f2703a.setVisibility(0);
                this.f2105l.setVisibility(8);
                return;
            }
        }
        if (z2) {
            d1 d1Var = (d1) this.f2104k;
            kI = K.J.a(d1Var.f2703a);
            kI.a(0.0f);
            kI.c(100L);
            kI.d(new p009h.i(d1Var, 4));
            kI2 = this.f2105l.i(0, 200L);
        } else {
            d1 d1Var2 = (d1) this.f2104k;
            K kA = K.J.a(d1Var2.f2703a);
            kA.a(1.0f);
            kA.c(200L);
            kA.d(new p009h.i(d1Var2, 0));
            kI = this.f2105l.i(8, 100L);
            kI2 = kA;
        }
        j jVar = new j();
        ArrayList arrayList = jVar.f2424a;
        arrayList.add(kI);
        View view = (View) kI.f405a.get();
        long duration = view != null ? view.animate().getDuration() : 0L;
        View view2 = (View) kI2.f405a.get();
        if (view2 != null) {
            view2.animate().setStartDelay(duration);
        }
        arrayList.add(kI2);
        jVar.b();
    }

    public final Context a0() {
        if (this.f2101h == null) {
            TypedValue typedValue = new TypedValue();
            this.g.getTheme().resolveAttribute(com.fortid.cryptowallet.R.attr.actionBarWidgetTheme, typedValue, true);
            int i2 = typedValue.resourceId;
            if (i2 != 0) {
                this.f2101h = new ContextThemeWrapper(this.g, i2);
            } else {
                this.f2101h = this.g;
            }
        }
        return this.f2101h;
    }

    public final void b0(View view) {
        InterfaceC0135l0 wrapper;
        ActionBarOverlayLayout actionBarOverlayLayout = (ActionBarOverlayLayout) view.findViewById(com.fortid.cryptowallet.R.id.decor_content_parent);
        this.f2102i = actionBarOverlayLayout;
        if (actionBarOverlayLayout != null) {
            actionBarOverlayLayout.setActionBarVisibilityCallback(this);
        }
        KeyEvent.Callback callbackFindViewById = view.findViewById(com.fortid.cryptowallet.R.id.action_bar);
        if (callbackFindViewById instanceof InterfaceC0135l0) {
            wrapper = (InterfaceC0135l0) callbackFindViewById;
        } else {
            if (!(callbackFindViewById instanceof Toolbar)) {
                throw new IllegalStateException("Can't make a decor toolbar out of ".concat(callbackFindViewById != null ? callbackFindViewById.getClass().getSimpleName() : "null"));
            }
            wrapper = ((Toolbar) callbackFindViewById).getWrapper();
        }
        this.f2104k = wrapper;
        this.f2105l = (ActionBarContextView) view.findViewById(com.fortid.cryptowallet.R.id.action_context_bar);
        ActionBarContainer actionBarContainer = (ActionBarContainer) view.findViewById(com.fortid.cryptowallet.R.id.action_bar_container);
        this.f2103j = actionBarContainer;
        InterfaceC0135l0 interfaceC0135l0 = this.f2104k;
        if (interfaceC0135l0 == null || this.f2105l == null || actionBarContainer == null) {
            throw new IllegalStateException(J.class.getSimpleName().concat(" can only be used with a compatible window decor layout"));
        }
        Context context = ((d1) interfaceC0135l0).f2703a.getContext();
        this.g = context;
        if ((((d1) this.f2104k).b & 4) != 0) {
            this.f2107n = true;
        }
        int i2 = context.getApplicationInfo().targetSdkVersion;
        this.f2104k.getClass();
        d0(context.getResources().getBoolean(com.fortid.cryptowallet.R.bool.abc_action_bar_embed_tabs));
        TypedArray typedArrayObtainStyledAttributes = this.g.obtainStyledAttributes(null, a.f1977a, com.fortid.cryptowallet.R.attr.actionBarStyle, 0);
        if (typedArrayObtainStyledAttributes.getBoolean(14, false)) {
            ActionBarOverlayLayout actionBarOverlayLayout2 = this.f2102i;
            if (!actionBarOverlayLayout2.g) {
                throw new IllegalStateException("Action bar must be in overlay mode (Window.FEATURE_OVERLAY_ACTION_BAR) to enable hide on content scroll");
            }
            this.f2097A = true;
            actionBarOverlayLayout2.setHideOnContentScrollEnabled(true);
        }
        int dimensionPixelSize = typedArrayObtainStyledAttributes.getDimensionPixelSize(12, 0);
        if (dimensionPixelSize != 0) {
            ActionBarContainer actionBarContainer2 = this.f2103j;
            WeakHashMap weakHashMap = K.J.f401a;
            B.k(actionBarContainer2, dimensionPixelSize);
        }
        typedArrayObtainStyledAttributes.recycle();
    }

    public final void c0(boolean z2) {
        if (this.f2107n) {
            return;
        }
        int i2 = z2 ? 4 : 0;
        d1 d1Var = (d1) this.f2104k;
        int i3 = d1Var.b;
        this.f2107n = true;
        d1Var.a((i2 & 4) | (i3 & (-5)));
    }

    public final void d0(boolean z2) {
        if (z2) {
            this.f2103j.setTabContainer(null);
            ((d1) this.f2104k).getClass();
        } else {
            ((d1) this.f2104k).getClass();
            this.f2103j.setTabContainer(null);
        }
        this.f2104k.getClass();
        ((d1) this.f2104k).f2703a.setCollapsible(false);
        this.f2102i.setHasNonEmbeddedTabs(false);
    }

    public final void e0(boolean z2) {
        boolean z3 = this.f2116w || !this.f2115v;
        View view = this.f2106m;
        g gVar = this.f2100D;
        if (!z3) {
            if (this.f2117x) {
                this.f2117x = false;
                j jVar = this.f2118y;
                if (jVar != null) {
                    jVar.a();
                }
                int i2 = this.f2113t;
                H h2 = this.f2098B;
                if (i2 != 0 || (!this.f2119z && !z2)) {
                    h2.a();
                    return;
                }
                this.f2103j.setAlpha(1.0f);
                this.f2103j.setTransitioning(true);
                j jVar2 = new j();
                float f = -this.f2103j.getHeight();
                if (z2) {
                    int[] iArr = {0, 0};
                    this.f2103j.getLocationInWindow(iArr);
                    f -= iArr[1];
                }
                K kA = K.J.a(this.f2103j);
                kA.e(f);
                View view2 = (View) kA.f405a.get();
                if (view2 != null) {
                    view2.animate().setUpdateListener(gVar != null ? new C0008i(gVar, view2) : null);
                }
                boolean z4 = jVar2.f2427e;
                ArrayList arrayList = jVar2.f2424a;
                if (!z4) {
                    arrayList.add(kA);
                }
                if (this.f2114u && view != null) {
                    K kA2 = K.J.a(view);
                    kA2.e(f);
                    if (!jVar2.f2427e) {
                        arrayList.add(kA2);
                    }
                }
                AccelerateInterpolator accelerateInterpolator = f2096E;
                boolean z5 = jVar2.f2427e;
                if (!z5) {
                    jVar2.f2425c = accelerateInterpolator;
                }
                if (!z5) {
                    jVar2.b = 250L;
                }
                if (!z5) {
                    jVar2.f2426d = h2;
                }
                this.f2118y = jVar2;
                jVar2.b();
                return;
            }
            return;
        }
        if (this.f2117x) {
            return;
        }
        this.f2117x = true;
        j jVar3 = this.f2118y;
        if (jVar3 != null) {
            jVar3.a();
        }
        this.f2103j.setVisibility(0);
        int i3 = this.f2113t;
        H h3 = this.f2099C;
        if (i3 == 0 && (this.f2119z || z2)) {
            this.f2103j.setTranslationY(0.0f);
            float f2 = -this.f2103j.getHeight();
            if (z2) {
                int[] iArr2 = {0, 0};
                this.f2103j.getLocationInWindow(iArr2);
                f2 -= iArr2[1];
            }
            this.f2103j.setTranslationY(f2);
            j jVar4 = new j();
            K kA3 = K.J.a(this.f2103j);
            kA3.e(0.0f);
            View view3 = (View) kA3.f405a.get();
            if (view3 != null) {
                view3.animate().setUpdateListener(gVar != null ? new C0008i(gVar, view3) : null);
            }
            boolean z6 = jVar4.f2427e;
            ArrayList arrayList2 = jVar4.f2424a;
            if (!z6) {
                arrayList2.add(kA3);
            }
            if (this.f2114u && view != null) {
                view.setTranslationY(f2);
                K kA4 = K.J.a(view);
                kA4.e(0.0f);
                if (!jVar4.f2427e) {
                    arrayList2.add(kA4);
                }
            }
            DecelerateInterpolator decelerateInterpolator = F;
            boolean z7 = jVar4.f2427e;
            if (!z7) {
                jVar4.f2425c = decelerateInterpolator;
            }
            if (!z7) {
                jVar4.b = 250L;
            }
            if (!z7) {
                jVar4.f2426d = h3;
            }
            this.f2118y = jVar4;
            jVar4.b();
        } else {
            this.f2103j.setAlpha(1.0f);
            this.f2103j.setTranslationY(0.0f);
            if (this.f2114u && view != null) {
                view.setTranslationY(0.0f);
            }
            h3.a();
        }
        ActionBarOverlayLayout actionBarOverlayLayout = this.f2102i;
        if (actionBarOverlayLayout != null) {
            WeakHashMap weakHashMap = K.J.f401a;
            AbstractC0033z.c(actionBarOverlayLayout);
        }
    }

    public J(Dialog dialog) {
        new ArrayList();
        this.f2112s = new ArrayList();
        this.f2113t = 0;
        this.f2114u = true;
        this.f2117x = true;
        this.f2098B = new H(this, 0);
        this.f2099C = new H(this, 1);
        this.f2100D = new g(22, this);
        b0(dialog.getWindow().getDecorView());
    }
}
