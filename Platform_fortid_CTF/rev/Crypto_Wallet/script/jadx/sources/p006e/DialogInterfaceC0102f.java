package p006e;

import A.a;
import K.C;
import K.InterfaceC0017i;
import K.J;
import P.e;
import android.content.Context;
import android.content.DialogInterface;
import android.graphics.drawable.Drawable;
import android.os.Bundle;
import android.text.TextUtils;
import android.util.TypedValue;
import android.view.ContextThemeWrapper;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ListAdapter;
import android.widget.TextView;
import androidx.activity.l;
import androidx.appcompat.app.AlertController$RecycleListView;
import androidx.core.widget.NestedScrollView;
import androidx.lifecycle.G;
import com.fortid.cryptowallet.R;
import com.google.android.material.datepicker.j;
import java.util.WeakHashMap;

/* JADX INFO: renamed from: e.f, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class DialogInterfaceC0102f extends l implements DialogInterface, InterfaceC0105i {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public z f2149d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final A f2150e;
    public final C0101e f;

    /* JADX WARN: Type inference failed for: r2v2, types: [e.A] */
    public DialogInterfaceC0102f(ContextThemeWrapper contextThemeWrapper, int i2) {
        int i3;
        int i4 = i(contextThemeWrapper, i2);
        if (i4 == 0) {
            TypedValue typedValue = new TypedValue();
            contextThemeWrapper.getTheme().resolveAttribute(R.attr.dialogTheme, typedValue, true);
            i3 = typedValue.resourceId;
        } else {
            i3 = i4;
        }
        super(contextThemeWrapper, i3);
        this.f2150e = new InterfaceC0017i() { // from class: e.A
            @Override // K.InterfaceC0017i
            public final boolean e(KeyEvent keyEvent) {
                return this.f2078a.k(keyEvent);
            }
        };
        n nVarF = f();
        if (i4 == 0) {
            TypedValue typedValue2 = new TypedValue();
            contextThemeWrapper.getTheme().resolveAttribute(R.attr.dialogTheme, typedValue2, true);
            i4 = typedValue2.resourceId;
        }
        ((z) nVarF).f2213T = i4;
        nVarF.c();
        this.f = new C0101e(getContext(), this, getWindow());
    }

    public static int i(Context context, int i2) {
        if (((i2 >>> 24) & 255) >= 1) {
            return i2;
        }
        TypedValue typedValue = new TypedValue();
        context.getTheme().resolveAttribute(R.attr.alertDialogTheme, typedValue, true);
        return typedValue.resourceId;
    }

    @Override // androidx.activity.l, android.app.Dialog
    public final void addContentView(View view, ViewGroup.LayoutParams layoutParams) {
        z zVar = (z) f();
        zVar.v();
        ((ViewGroup) zVar.f2195A.findViewById(android.R.id.content)).addView(view, layoutParams);
        zVar.f2229m.a(zVar.f2228l.getCallback());
    }

    @Override // android.app.Dialog, android.content.DialogInterface
    public final void dismiss() {
        super.dismiss();
        f().d();
    }

    @Override // android.app.Dialog, android.view.Window.Callback
    public final boolean dispatchKeyEvent(KeyEvent keyEvent) {
        return a.B(this.f2150e, getWindow().getDecorView(), this, keyEvent);
    }

    public final n f() {
        if (this.f2149d == null) {
            l lVar = n.f2161a;
            this.f2149d = new z(getContext(), getWindow(), this, this);
        }
        return this.f2149d;
    }

    @Override // android.app.Dialog
    public final View findViewById(int i2) {
        z zVar = (z) f();
        zVar.v();
        return zVar.f2228l.findViewById(i2);
    }

    public final void g() {
        G.b(getWindow().getDecorView(), this);
        e.Q(getWindow().getDecorView(), this);
        e.R(getWindow().getDecorView(), this);
    }

    public final void h(Bundle bundle) {
        f().a();
        super.onCreate(bundle);
        f().c();
    }

    @Override // android.app.Dialog
    public final void invalidateOptionsMenu() {
        z zVar = (z) f();
        if (zVar.f2231o != null) {
            zVar.z();
            zVar.f2231o.getClass();
            zVar.A(0);
        }
    }

    public final void j(CharSequence charSequence) {
        super.setTitle(charSequence);
        f().k(charSequence);
    }

    public final boolean k(KeyEvent keyEvent) {
        return super.dispatchKeyEvent(keyEvent);
    }

    @Override // androidx.activity.l, android.app.Dialog
    public final void onCreate(Bundle bundle) {
        int i2;
        ListAdapter listAdapter;
        View viewFindViewById;
        h(bundle);
        C0101e c0101e = this.f;
        c0101e.b.setContentView(c0101e.f2142q);
        Window window = c0101e.f2130c;
        View viewFindViewById2 = window.findViewById(R.id.parentPanel);
        View viewFindViewById3 = viewFindViewById2.findViewById(R.id.topPanel);
        View viewFindViewById4 = viewFindViewById2.findViewById(R.id.contentPanel);
        View viewFindViewById5 = viewFindViewById2.findViewById(R.id.buttonPanel);
        ViewGroup viewGroup = (ViewGroup) viewFindViewById2.findViewById(R.id.customPanel);
        window.setFlags(131072, 131072);
        viewGroup.setVisibility(8);
        View viewFindViewById6 = viewGroup.findViewById(R.id.topPanel);
        View viewFindViewById7 = viewGroup.findViewById(R.id.contentPanel);
        View viewFindViewById8 = viewGroup.findViewById(R.id.buttonPanel);
        ViewGroup viewGroupA = C0101e.a(viewFindViewById6, viewFindViewById3);
        ViewGroup viewGroupA2 = C0101e.a(viewFindViewById7, viewFindViewById4);
        ViewGroup viewGroupA3 = C0101e.a(viewFindViewById8, viewFindViewById5);
        NestedScrollView nestedScrollView = (NestedScrollView) window.findViewById(R.id.scrollView);
        c0101e.f2134i = nestedScrollView;
        nestedScrollView.setFocusable(false);
        c0101e.f2134i.setNestedScrollingEnabled(false);
        TextView textView = (TextView) viewGroupA2.findViewById(android.R.id.message);
        c0101e.f2138m = textView;
        if (textView != null) {
            textView.setVisibility(8);
            c0101e.f2134i.removeView(c0101e.f2138m);
            if (c0101e.f2132e != null) {
                ViewGroup viewGroup2 = (ViewGroup) c0101e.f2134i.getParent();
                int iIndexOfChild = viewGroup2.indexOfChild(c0101e.f2134i);
                viewGroup2.removeViewAt(iIndexOfChild);
                viewGroup2.addView(c0101e.f2132e, iIndexOfChild, new ViewGroup.LayoutParams(-1, -1));
            } else {
                viewGroupA2.setVisibility(8);
            }
        }
        Button button = (Button) viewGroupA3.findViewById(android.R.id.button1);
        c0101e.f = button;
        j jVar = c0101e.f2148w;
        button.setOnClickListener(jVar);
        if (TextUtils.isEmpty(null)) {
            c0101e.f.setVisibility(8);
            i2 = 0;
        } else {
            c0101e.f.setText((CharSequence) null);
            c0101e.f.setVisibility(0);
            i2 = 1;
        }
        Button button2 = (Button) viewGroupA3.findViewById(android.R.id.button2);
        c0101e.g = button2;
        button2.setOnClickListener(jVar);
        if (TextUtils.isEmpty(null)) {
            c0101e.g.setVisibility(8);
        } else {
            c0101e.g.setText((CharSequence) null);
            c0101e.g.setVisibility(0);
            i2 |= 2;
        }
        Button button3 = (Button) viewGroupA3.findViewById(android.R.id.button3);
        c0101e.f2133h = button3;
        button3.setOnClickListener(jVar);
        if (TextUtils.isEmpty(null)) {
            c0101e.f2133h.setVisibility(8);
        } else {
            c0101e.f2133h.setText((CharSequence) null);
            c0101e.f2133h.setVisibility(0);
            i2 |= 4;
        }
        TypedValue typedValue = new TypedValue();
        c0101e.f2129a.getTheme().resolveAttribute(R.attr.alertDialogCenterButtons, typedValue, true);
        if (typedValue.data != 0) {
            if (i2 == 1) {
                Button button4 = c0101e.f;
                LinearLayout.LayoutParams layoutParams = (LinearLayout.LayoutParams) button4.getLayoutParams();
                layoutParams.gravity = 1;
                layoutParams.weight = 0.5f;
                button4.setLayoutParams(layoutParams);
            } else if (i2 == 2) {
                Button button5 = c0101e.g;
                LinearLayout.LayoutParams layoutParams2 = (LinearLayout.LayoutParams) button5.getLayoutParams();
                layoutParams2.gravity = 1;
                layoutParams2.weight = 0.5f;
                button5.setLayoutParams(layoutParams2);
            } else if (i2 == 4) {
                Button button6 = c0101e.f2133h;
                LinearLayout.LayoutParams layoutParams3 = (LinearLayout.LayoutParams) button6.getLayoutParams();
                layoutParams3.gravity = 1;
                layoutParams3.weight = 0.5f;
                button6.setLayoutParams(layoutParams3);
            }
        }
        if (i2 == 0) {
            viewGroupA3.setVisibility(8);
        }
        if (c0101e.f2139n != null) {
            viewGroupA.addView(c0101e.f2139n, 0, new ViewGroup.LayoutParams(-1, -2));
            window.findViewById(R.id.title_template).setVisibility(8);
        } else {
            c0101e.f2136k = (ImageView) window.findViewById(android.R.id.icon);
            if (TextUtils.isEmpty(c0101e.f2131d) || !c0101e.f2146u) {
                window.findViewById(R.id.title_template).setVisibility(8);
                c0101e.f2136k.setVisibility(8);
                viewGroupA.setVisibility(8);
            } else {
                TextView textView2 = (TextView) window.findViewById(R.id.alertTitle);
                c0101e.f2137l = textView2;
                textView2.setText(c0101e.f2131d);
                Drawable drawable = c0101e.f2135j;
                if (drawable != null) {
                    c0101e.f2136k.setImageDrawable(drawable);
                } else {
                    c0101e.f2137l.setPadding(c0101e.f2136k.getPaddingLeft(), c0101e.f2136k.getPaddingTop(), c0101e.f2136k.getPaddingRight(), c0101e.f2136k.getPaddingBottom());
                    c0101e.f2136k.setVisibility(8);
                }
            }
        }
        boolean z2 = viewGroup.getVisibility() != 8;
        int i3 = (viewGroupA == null || viewGroupA.getVisibility() == 8) ? 0 : 1;
        boolean z3 = viewGroupA3.getVisibility() != 8;
        if (!z3 && (viewFindViewById = viewGroupA2.findViewById(R.id.textSpacerNoButtons)) != null) {
            viewFindViewById.setVisibility(0);
        }
        if (i3 != 0) {
            NestedScrollView nestedScrollView2 = c0101e.f2134i;
            if (nestedScrollView2 != null) {
                nestedScrollView2.setClipToPadding(true);
            }
            View viewFindViewById9 = c0101e.f2132e != null ? viewGroupA.findViewById(R.id.titleDividerNoCustom) : null;
            if (viewFindViewById9 != null) {
                viewFindViewById9.setVisibility(0);
            }
        } else {
            View viewFindViewById10 = viewGroupA2.findViewById(R.id.textSpacerNoTitle);
            if (viewFindViewById10 != null) {
                viewFindViewById10.setVisibility(0);
            }
        }
        AlertController$RecycleListView alertController$RecycleListView = c0101e.f2132e;
        if (alertController$RecycleListView != null) {
            alertController$RecycleListView.getClass();
            if (!z3 || i3 == 0) {
                alertController$RecycleListView.setPadding(alertController$RecycleListView.getPaddingLeft(), i3 != 0 ? alertController$RecycleListView.getPaddingTop() : alertController$RecycleListView.f979a, alertController$RecycleListView.getPaddingRight(), z3 ? alertController$RecycleListView.getPaddingBottom() : alertController$RecycleListView.b);
            }
        }
        if (!z2) {
            View view = c0101e.f2132e;
            if (view == null) {
                view = c0101e.f2134i;
            }
            if (view != null) {
                int i4 = (z3 ? 2 : 0) | i3;
                View viewFindViewById11 = window.findViewById(R.id.scrollIndicatorUp);
                View viewFindViewById12 = window.findViewById(R.id.scrollIndicatorDown);
                WeakHashMap weakHashMap = J.f401a;
                C.b(view, i4, 3);
                if (viewFindViewById11 != null) {
                    viewGroupA2.removeView(viewFindViewById11);
                }
                if (viewFindViewById12 != null) {
                    viewGroupA2.removeView(viewFindViewById12);
                }
            }
        }
        AlertController$RecycleListView alertController$RecycleListView2 = c0101e.f2132e;
        if (alertController$RecycleListView2 == null || (listAdapter = c0101e.f2140o) == null) {
            return;
        }
        alertController$RecycleListView2.setAdapter(listAdapter);
        int i5 = c0101e.f2141p;
        if (i5 > -1) {
            alertController$RecycleListView2.setItemChecked(i5, true);
            alertController$RecycleListView2.setSelection(i5);
        }
    }

    @Override // android.app.Dialog, android.view.KeyEvent.Callback
    public final boolean onKeyDown(int i2, KeyEvent keyEvent) {
        NestedScrollView nestedScrollView = this.f.f2134i;
        if (nestedScrollView == null || !nestedScrollView.i(keyEvent)) {
            return super.onKeyDown(i2, keyEvent);
        }
        return true;
    }

    @Override // android.app.Dialog, android.view.KeyEvent.Callback
    public final boolean onKeyUp(int i2, KeyEvent keyEvent) {
        NestedScrollView nestedScrollView = this.f.f2134i;
        if (nestedScrollView == null || !nestedScrollView.i(keyEvent)) {
            return super.onKeyUp(i2, keyEvent);
        }
        return true;
    }

    @Override // androidx.activity.l, android.app.Dialog
    public final void onStop() {
        super.onStop();
        z zVar = (z) f();
        zVar.z();
        J j2 = zVar.f2231o;
        if (j2 != null) {
            j2.f2119z = false;
            p009h.j jVar = j2.f2118y;
            if (jVar != null) {
                jVar.a();
            }
        }
    }

    @Override // androidx.activity.l, android.app.Dialog
    public final void setContentView(int i2) {
        g();
        f().h(i2);
    }

    @Override // android.app.Dialog
    public final void setTitle(int i2) {
        super.setTitle(i2);
        f().k(getContext().getString(i2));
    }

    @Override // androidx.activity.l, android.app.Dialog
    public final void setContentView(View view) {
        g();
        f().i(view);
    }

    @Override // android.app.Dialog
    public final void setTitle(CharSequence charSequence) {
        j(charSequence);
        C0101e c0101e = this.f;
        c0101e.f2131d = charSequence;
        TextView textView = c0101e.f2137l;
        if (textView != null) {
            textView.setText(charSequence);
        }
    }

    @Override // androidx.activity.l, android.app.Dialog
    public final void setContentView(View view, ViewGroup.LayoutParams layoutParams) {
        g();
        f().j(view, layoutParams);
    }
}
