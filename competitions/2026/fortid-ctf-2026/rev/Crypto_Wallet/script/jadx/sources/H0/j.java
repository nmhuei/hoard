package H0;

import K.B;
import K.J;
import android.accessibilityservice.AccessibilityServiceInfo;
import android.animation.TimeInterpolator;
import android.content.Context;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;
import android.view.LayoutInflater;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.accessibility.AccessibilityManager;
import android.view.animation.LinearInterpolator;
import com.fortid.cryptowallet.R;
import com.google.android.material.behavior.SwipeDismissBehavior;
import com.google.android.material.snackbar.SnackbarContentLayout;
import java.util.List;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class j {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f238a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f239c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final TimeInterpolator f240d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final TimeInterpolator f241e;
    public final TimeInterpolator f;
    public final ViewGroup g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Context f242h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final i f243i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final SnackbarContentLayout f244j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final d f245k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f246l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f247m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f248n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f249o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f250p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f251q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final AccessibilityManager f252r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final g f253s = new g(this);

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public static final U.a f232t = p018l0.a.b;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public static final LinearInterpolator f233u = p018l0.a.f2874a;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public static final U.a f234v = p018l0.a.f2876d;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public static final int[] f236x = {R.attr.snackbarStyle};

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final String f237y = j.class.getSimpleName();

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public static final Handler f235w = new Handler(Looper.getMainLooper(), new c());

    public j(Context context, ViewGroup viewGroup, SnackbarContentLayout snackbarContentLayout, SnackbarContentLayout snackbarContentLayout2) {
        int i2 = 0;
        this.f245k = new d(this, i2);
        if (snackbarContentLayout == null) {
            throw new IllegalArgumentException("Transient bottom bar must have non-null content");
        }
        if (snackbarContentLayout2 == null) {
            throw new IllegalArgumentException("Transient bottom bar must have non-null callback");
        }
        this.g = viewGroup;
        this.f244j = snackbarContentLayout2;
        this.f242h = context;
        p044z0.k.c(context, p044z0.k.f3577a, "Theme.AppCompat");
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(context);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(f236x);
        int resourceId = typedArrayObtainStyledAttributes.getResourceId(0, -1);
        typedArrayObtainStyledAttributes.recycle();
        i iVar = (i) layoutInflaterFrom.inflate(resourceId != -1 ? R.layout.mtrl_layout_snackbar : R.layout.design_layout_snackbar, viewGroup, false);
        this.f243i = iVar;
        iVar.setBaseTransientBottomBar(this);
        float actionTextColorAlpha = iVar.getActionTextColorAlpha();
        if (actionTextColorAlpha != 1.0f) {
            snackbarContentLayout.b.setTextColor(p015k.c.h(p015k.c.e(snackbarContentLayout, R.attr.colorSurface), snackbarContentLayout.b.getCurrentTextColor(), actionTextColorAlpha));
        }
        snackbarContentLayout.setMaxInlineActionWidth(iVar.getMaxInlineActionWidth());
        iVar.addView(snackbarContentLayout);
        WeakHashMap weakHashMap = J.f401a;
        iVar.setAccessibilityLiveRegion(1);
        iVar.setImportantForAccessibility(1);
        iVar.setFitsSystemWindows(true);
        B.l(iVar, new e(this));
        J.l(iVar, new f(i2, this));
        this.f252r = (AccessibilityManager) context.getSystemService("accessibility");
        this.f239c = A.a.l0(context, R.attr.motionDurationLong2, 250);
        this.f238a = A.a.l0(context, R.attr.motionDurationLong2, 150);
        this.b = A.a.l0(context, R.attr.motionDurationMedium1, 75);
        this.f240d = A.a.m0(context, R.attr.motionEasingEmphasizedInterpolator, f233u);
        this.f = A.a.m0(context, R.attr.motionEasingEmphasizedInterpolator, f234v);
        this.f241e = A.a.m0(context, R.attr.motionEasingEmphasizedInterpolator, f232t);
    }

    public final void a(int i2) {
        n nVarJ = n.j();
        g gVar = this.f253s;
        synchronized (nVarJ.f260a) {
            try {
                if (nVarJ.k(gVar)) {
                    nVarJ.b((m) nVarJ.f261c, i2);
                } else {
                    m mVar = (m) nVarJ.f262d;
                    if (mVar != null && mVar.f257a.get() == gVar) {
                        nVarJ.b((m) nVarJ.f262d, i2);
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void b() {
        n nVarJ = n.j();
        g gVar = this.f253s;
        synchronized (nVarJ.f260a) {
            try {
                if (nVarJ.k(gVar)) {
                    nVarJ.f261c = null;
                    if (((m) nVarJ.f262d) != null) {
                        nVarJ.t();
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
        ViewParent parent = this.f243i.getParent();
        if (parent instanceof ViewGroup) {
            ((ViewGroup) parent).removeView(this.f243i);
        }
    }

    public final void c() {
        n nVarJ = n.j();
        g gVar = this.f253s;
        synchronized (nVarJ.f260a) {
            try {
                if (nVarJ.k(gVar)) {
                    nVarJ.s((m) nVarJ.f261c);
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void d() {
        List<AccessibilityServiceInfo> enabledAccessibilityServiceList;
        boolean z2 = true;
        AccessibilityManager accessibilityManager = this.f252r;
        if (accessibilityManager != null && ((enabledAccessibilityServiceList = accessibilityManager.getEnabledAccessibilityServiceList(1)) == null || !enabledAccessibilityServiceList.isEmpty())) {
            z2 = false;
        }
        i iVar = this.f243i;
        if (z2) {
            iVar.post(new d(this, 2));
            return;
        }
        if (iVar.getParent() != null) {
            iVar.setVisibility(0);
        }
        c();
    }

    public final void e() {
        i iVar = this.f243i;
        ViewGroup.LayoutParams layoutParams = iVar.getLayoutParams();
        boolean z2 = layoutParams instanceof ViewGroup.MarginLayoutParams;
        String str = f237y;
        if (!z2) {
            Log.w(str, "Unable to update margins because layout params are not MarginLayoutParams");
            return;
        }
        if (iVar.f230j == null) {
            Log.w(str, "Unable to update margins because original view margins are not set");
            return;
        }
        if (iVar.getParent() == null) {
            return;
        }
        int i2 = this.f246l;
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) layoutParams;
        Rect rect = iVar.f230j;
        int i3 = rect.bottom + i2;
        int i4 = rect.left + this.f247m;
        int i5 = rect.right + this.f248n;
        int i6 = rect.top;
        boolean z3 = (marginLayoutParams.bottomMargin == i3 && marginLayoutParams.leftMargin == i4 && marginLayoutParams.rightMargin == i5 && marginLayoutParams.topMargin == i6) ? false : true;
        if (z3) {
            marginLayoutParams.bottomMargin = i3;
            marginLayoutParams.leftMargin = i4;
            marginLayoutParams.rightMargin = i5;
            marginLayoutParams.topMargin = i6;
            iVar.requestLayout();
        }
        if ((z3 || this.f250p != this.f249o) && Build.VERSION.SDK_INT >= 29 && this.f249o > 0) {
            ViewGroup.LayoutParams layoutParams2 = iVar.getLayoutParams();
            if ((layoutParams2 instanceof p039x.d) && (((p039x.d) layoutParams2).f3469a instanceof SwipeDismissBehavior)) {
                d dVar = this.f245k;
                iVar.removeCallbacks(dVar);
                iVar.post(dVar);
            }
        }
    }
}
