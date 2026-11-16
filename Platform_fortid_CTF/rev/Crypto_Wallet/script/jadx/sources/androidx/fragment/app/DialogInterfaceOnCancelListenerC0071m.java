package androidx.fragment.app;

import android.app.Activity;
import android.app.Dialog;
import android.content.Context;
import android.content.DialogInterface;
import android.os.Bundle;
import android.os.Handler;
import android.util.Log;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import com.fortid.cryptowallet.R;
import java.io.PrintWriter;
import p006e.AbstractActivityC0104h;

/* JADX INFO: renamed from: androidx.fragment.app.m, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public class DialogInterfaceOnCancelListenerC0071m extends AbstractComponentCallbacksC0075q implements DialogInterface.OnCancelListener, DialogInterface.OnDismissListener {

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public final DialogInterfaceOnCancelListenerC0068j f1363T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public final DialogInterfaceOnDismissListenerC0069k f1364U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public int f1365V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public int f1366W;

    /* JADX INFO: renamed from: X, reason: collision with root package name */
    public boolean f1367X;

    /* JADX INFO: renamed from: Y, reason: collision with root package name */
    public boolean f1368Y;

    /* JADX INFO: renamed from: Z, reason: collision with root package name */
    public int f1369Z;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public boolean f1370a0;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public final C.g f1371b0;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public Dialog f1372c0;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public boolean f1373d0;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public boolean f1374e0;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public boolean f1375f0;

    public DialogInterfaceOnCancelListenerC0071m() {
        new I0.E(8, this);
        this.f1363T = new DialogInterfaceOnCancelListenerC0068j(this);
        this.f1364U = new DialogInterfaceOnDismissListenerC0069k(this);
        this.f1365V = 0;
        this.f1366W = 0;
        this.f1367X = true;
        this.f1368Y = true;
        this.f1369Z = -1;
        this.f1371b0 = new C.g(17, this);
        this.f1375f0 = false;
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void A(Bundle bundle) {
        Bundle bundle2;
        this.f1388C = true;
        if (this.f1372c0 == null || bundle == null || (bundle2 = bundle.getBundle("android:savedDialogState")) == null) {
            return;
        }
        this.f1372c0.onRestoreInstanceState(bundle2);
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void B(LayoutInflater layoutInflater, ViewGroup viewGroup, Bundle bundle) {
        Bundle bundle2;
        super.B(layoutInflater, viewGroup, bundle);
        if (this.f1390E != null || this.f1372c0 == null || bundle == null || (bundle2 = bundle.getBundle("android:savedDialogState")) == null) {
            return;
        }
        this.f1372c0.onRestoreInstanceState(bundle2);
    }

    public Dialog H() {
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "onCreateDialog called for DialogFragment " + this);
        }
        return new androidx.activity.l(C(), this.f1366W);
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final P.e e() {
        return new C0070l(this, new C0073o(this));
    }

    @Override // android.content.DialogInterface.OnCancelListener
    public void onCancel(DialogInterface dialogInterface) {
    }

    @Override // android.content.DialogInterface.OnDismissListener
    public void onDismiss(DialogInterface dialogInterface) {
        if (this.f1373d0) {
            return;
        }
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "onDismiss called for DialogFragment " + this);
        }
        if (this.f1374e0) {
            return;
        }
        this.f1374e0 = true;
        Dialog dialog = this.f1372c0;
        if (dialog != null) {
            dialog.setOnDismissListener(null);
            this.f1372c0.dismiss();
        }
        this.f1373d0 = true;
        if (this.f1369Z >= 0) {
            G gJ = j();
            int i2 = this.f1369Z;
            if (i2 < 0) {
                throw new IllegalArgumentException(X.d.d("Bad id: ", i2));
            }
            gJ.v(new F(gJ, i2), true);
            this.f1369Z = -1;
            return;
        }
        C0059a c0059a = new C0059a(j());
        c0059a.f1327o = true;
        G g = this.f1417r;
        if (g != null && g != c0059a.f1328p) {
            throw new IllegalStateException("Cannot remove Fragment attached to a different FragmentManager. Fragment " + toString() + " is already attached to a FragmentManager.");
        }
        c0059a.b(new M(3, this));
        if (c0059a.f1329q) {
            throw new IllegalStateException("commit already called");
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Commit: " + c0059a);
            PrintWriter printWriter = new PrintWriter(new O());
            c0059a.d("  ", printWriter, true);
            printWriter.close();
        }
        c0059a.f1329q = true;
        boolean z2 = c0059a.g;
        G g2 = c0059a.f1328p;
        if (z2) {
            c0059a.f1330r = g2.f1254i.getAndIncrement();
        } else {
            c0059a.f1330r = -1;
        }
        g2.v(c0059a, true);
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void p() {
        this.f1388C = true;
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void r(AbstractActivityC0104h abstractActivityC0104h) {
        super.r(abstractActivityC0104h);
        this.f1399O.d(this.f1371b0);
        this.f1374e0 = false;
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public void s(Bundle bundle) {
        super.s(bundle);
        new Handler();
        this.f1368Y = this.f1422w == 0;
        if (bundle != null) {
            this.f1365V = bundle.getInt("android:style", 0);
            this.f1366W = bundle.getInt("android:theme", 0);
            this.f1367X = bundle.getBoolean("android:cancelable", true);
            this.f1368Y = bundle.getBoolean("android:showsDialog", this.f1368Y);
            this.f1369Z = bundle.getInt("android:backStackId", -1);
        }
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void u() {
        this.f1388C = true;
        Dialog dialog = this.f1372c0;
        if (dialog != null) {
            this.f1373d0 = true;
            dialog.setOnDismissListener(null);
            this.f1372c0.dismiss();
            if (!this.f1374e0) {
                onDismiss(this.f1372c0);
            }
            this.f1372c0 = null;
            this.f1375f0 = false;
        }
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void v() {
        this.f1388C = true;
        if (!this.f1374e0) {
            this.f1374e0 = true;
        }
        C.g gVar = this.f1371b0;
        androidx.lifecycle.x xVar = this.f1399O;
        xVar.getClass();
        androidx.lifecycle.x.a("removeObserver");
        androidx.lifecycle.w wVar = (androidx.lifecycle.w) xVar.b.b(gVar);
        if (wVar == null) {
            return;
        }
        wVar.d();
        wVar.c(false);
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final LayoutInflater w(Bundle bundle) {
        LayoutInflater layoutInflaterW = super.w(bundle);
        boolean z2 = this.f1368Y;
        if (!z2 || this.f1370a0) {
            if (Log.isLoggable("FragmentManager", 2)) {
                String str = "getting layout inflater for DialogFragment " + this;
                if (this.f1368Y) {
                    Log.d("FragmentManager", "mCreatingDialog = true: " + str);
                } else {
                    Log.d("FragmentManager", "mShowsDialog = false: " + str);
                }
            }
            return layoutInflaterW;
        }
        if (z2 && !this.f1375f0) {
            try {
                this.f1370a0 = true;
                Dialog dialogH = H();
                this.f1372c0 = dialogH;
                if (this.f1368Y) {
                    int i2 = this.f1365V;
                    if (i2 == 1 || i2 == 2) {
                        dialogH.requestWindowFeature(1);
                    } else if (i2 == 3) {
                        Window window = dialogH.getWindow();
                        if (window != null) {
                            window.addFlags(24);
                        }
                        dialogH.requestWindowFeature(1);
                    }
                    Context contextH = h();
                    if (contextH instanceof Activity) {
                        this.f1372c0.setOwnerActivity((Activity) contextH);
                    }
                    this.f1372c0.setCancelable(this.f1367X);
                    this.f1372c0.setOnCancelListener(this.f1363T);
                    this.f1372c0.setOnDismissListener(this.f1364U);
                    this.f1375f0 = true;
                } else {
                    this.f1372c0 = null;
                }
                this.f1370a0 = false;
            } catch (Throwable th) {
                this.f1370a0 = false;
                throw th;
            }
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.d("FragmentManager", "get layout inflater for DialogFragment " + this + " from dialog context");
        }
        Dialog dialog = this.f1372c0;
        return dialog != null ? layoutInflaterW.cloneInContext(dialog.getContext()) : layoutInflaterW;
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public void x(Bundle bundle) {
        Dialog dialog = this.f1372c0;
        if (dialog != null) {
            Bundle bundleOnSaveInstanceState = dialog.onSaveInstanceState();
            bundleOnSaveInstanceState.putBoolean("android:dialogShowing", false);
            bundle.putBundle("android:savedDialogState", bundleOnSaveInstanceState);
        }
        int i2 = this.f1365V;
        if (i2 != 0) {
            bundle.putInt("android:style", i2);
        }
        int i3 = this.f1366W;
        if (i3 != 0) {
            bundle.putInt("android:theme", i3);
        }
        boolean z2 = this.f1367X;
        if (!z2) {
            bundle.putBoolean("android:cancelable", z2);
        }
        boolean z3 = this.f1368Y;
        if (!z3) {
            bundle.putBoolean("android:showsDialog", z3);
        }
        int i4 = this.f1369Z;
        if (i4 != -1) {
            bundle.putInt("android:backStackId", i4);
        }
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public void y() {
        this.f1388C = true;
        Dialog dialog = this.f1372c0;
        if (dialog != null) {
            this.f1373d0 = false;
            dialog.show();
            View decorView = this.f1372c0.getWindow().getDecorView();
            androidx.lifecycle.G.b(decorView, this);
            decorView.setTag(R.id.view_tree_view_model_store_owner, this);
            P.e.Q(decorView, this);
        }
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public void z() {
        this.f1388C = true;
        Dialog dialog = this.f1372c0;
        if (dialog != null) {
            dialog.hide();
        }
    }
}
