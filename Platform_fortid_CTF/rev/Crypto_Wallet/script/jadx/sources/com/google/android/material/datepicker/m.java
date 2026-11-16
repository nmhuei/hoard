package com.google.android.material.datepicker;

import I0.ViewOnClickListenerC0000a;
import K.B;
import K.J;
import K.i0;
import K.j0;
import K.k0;
import android.app.Dialog;
import android.content.Context;
import android.content.DialogInterface;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.InsetDrawable;
import android.graphics.drawable.StateListDrawable;
import android.os.Build;
import android.os.Bundle;
import android.text.TextUtils;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.widget.LinearLayout;
import android.widget.TextView;
import androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m;
import com.fortid.cryptowallet.R;
import com.google.android.material.internal.CheckableImageButton;
import java.util.Calendar;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class m<S> extends DialogInterfaceOnCancelListenerC0071m {
    public F0.g A0;

    /* JADX INFO: renamed from: B0, reason: collision with root package name */
    public boolean f1787B0;

    /* JADX INFO: renamed from: C0, reason: collision with root package name */
    public CharSequence f1788C0;

    /* JADX INFO: renamed from: D0, reason: collision with root package name */
    public CharSequence f1789D0;
    public final LinkedHashSet g0;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public final LinkedHashSet f1790h0;

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public int f1791i0;

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public t f1792j0;

    /* JADX INFO: renamed from: k0, reason: collision with root package name */
    public b f1793k0;

    /* JADX INFO: renamed from: l0, reason: collision with root package name */
    public k f1794l0;

    /* JADX INFO: renamed from: m0, reason: collision with root package name */
    public int f1795m0;

    /* JADX INFO: renamed from: n0, reason: collision with root package name */
    public CharSequence f1796n0;

    /* JADX INFO: renamed from: o0, reason: collision with root package name */
    public boolean f1797o0;

    /* JADX INFO: renamed from: p0, reason: collision with root package name */
    public int f1798p0;

    /* JADX INFO: renamed from: q0, reason: collision with root package name */
    public int f1799q0;

    /* JADX INFO: renamed from: r0, reason: collision with root package name */
    public CharSequence f1800r0;

    /* JADX INFO: renamed from: s0, reason: collision with root package name */
    public int f1801s0;

    /* JADX INFO: renamed from: t0, reason: collision with root package name */
    public CharSequence f1802t0;

    /* JADX INFO: renamed from: u0, reason: collision with root package name */
    public int f1803u0;
    public CharSequence v0;

    /* JADX INFO: renamed from: w0, reason: collision with root package name */
    public int f1804w0;

    /* JADX INFO: renamed from: x0, reason: collision with root package name */
    public CharSequence f1805x0;

    /* JADX INFO: renamed from: y0, reason: collision with root package name */
    public TextView f1806y0;

    /* JADX INFO: renamed from: z0, reason: collision with root package name */
    public CheckableImageButton f1807z0;

    public m() {
        new LinkedHashSet();
        new LinkedHashSet();
        this.g0 = new LinkedHashSet();
        this.f1790h0 = new LinkedHashSet();
    }

    public static int J(Context context) {
        Resources resources = context.getResources();
        int dimensionPixelOffset = resources.getDimensionPixelOffset(R.dimen.mtrl_calendar_content_padding);
        Calendar calendarB = w.b();
        calendarB.set(5, 1);
        Calendar calendarA = w.a(calendarB);
        calendarA.get(2);
        calendarA.get(1);
        int maximum = calendarA.getMaximum(7);
        calendarA.getActualMaximum(5);
        calendarA.getTimeInMillis();
        int dimensionPixelSize = resources.getDimensionPixelSize(R.dimen.mtrl_calendar_day_width) * maximum;
        return ((maximum - 1) * resources.getDimensionPixelOffset(R.dimen.mtrl_calendar_month_horizontal_padding)) + dimensionPixelSize + (dimensionPixelOffset * 2);
    }

    public static boolean K(Context context, int i2) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(A.a.n0(context, R.attr.materialCalendarStyle, k.class.getCanonicalName()).data, new int[]{i2});
        boolean z2 = typedArrayObtainStyledAttributes.getBoolean(0, false);
        typedArrayObtainStyledAttributes.recycle();
        return z2;
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m
    public final Dialog H() {
        Context contextC = C();
        C();
        int i2 = this.f1791i0;
        if (i2 == 0) {
            I();
            throw null;
        }
        Dialog dialog = new Dialog(contextC, i2);
        Context context = dialog.getContext();
        this.f1797o0 = K(context, android.R.attr.windowFullscreen);
        this.A0 = new F0.g(context, null, R.attr.materialCalendarStyle, R.style.Widget_MaterialComponents_MaterialCalendar);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(null, p016k0.a.f2847m, R.attr.materialCalendarStyle, R.style.Widget_MaterialComponents_MaterialCalendar);
        int color = typedArrayObtainStyledAttributes.getColor(1, 0);
        typedArrayObtainStyledAttributes.recycle();
        this.A0.i(context);
        this.A0.l(ColorStateList.valueOf(color));
        F0.g gVar = this.A0;
        View decorView = dialog.getWindow().getDecorView();
        WeakHashMap weakHashMap = J.f401a;
        gVar.k(B.e(decorView));
        return dialog;
    }

    public final void I() {
        if (this.f.getParcelable("DATE_SELECTOR_KEY") != null) {
            throw new ClassCastException();
        }
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m, android.content.DialogInterface.OnCancelListener
    public final void onCancel(DialogInterface dialogInterface) {
        Iterator it = this.g0.iterator();
        while (it.hasNext()) {
            ((DialogInterface.OnCancelListener) it.next()).onCancel(dialogInterface);
        }
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m, android.content.DialogInterface.OnDismissListener
    public final void onDismiss(DialogInterface dialogInterface) {
        Iterator it = this.f1790h0.iterator();
        while (it.hasNext()) {
            ((DialogInterface.OnDismissListener) it.next()).onDismiss(dialogInterface);
        }
        ViewGroup viewGroup = (ViewGroup) this.f1390E;
        if (viewGroup != null) {
            viewGroup.removeAllViews();
        }
        super.onDismiss(dialogInterface);
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m, androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void s(Bundle bundle) {
        super.s(bundle);
        if (bundle == null) {
            bundle = this.f;
        }
        this.f1791i0 = bundle.getInt("OVERRIDE_THEME_RES_ID");
        if (bundle.getParcelable("DATE_SELECTOR_KEY") != null) {
            throw new ClassCastException();
        }
        this.f1793k0 = (b) bundle.getParcelable("CALENDAR_CONSTRAINTS_KEY");
        if (bundle.getParcelable("DAY_VIEW_DECORATOR_KEY") != null) {
            throw new ClassCastException();
        }
        this.f1795m0 = bundle.getInt("TITLE_TEXT_RES_ID_KEY");
        this.f1796n0 = bundle.getCharSequence("TITLE_TEXT_KEY");
        this.f1798p0 = bundle.getInt("INPUT_MODE_KEY");
        this.f1799q0 = bundle.getInt("POSITIVE_BUTTON_TEXT_RES_ID_KEY");
        this.f1800r0 = bundle.getCharSequence("POSITIVE_BUTTON_TEXT_KEY");
        this.f1801s0 = bundle.getInt("POSITIVE_BUTTON_CONTENT_DESCRIPTION_RES_ID_KEY");
        this.f1802t0 = bundle.getCharSequence("POSITIVE_BUTTON_CONTENT_DESCRIPTION_KEY");
        this.f1803u0 = bundle.getInt("NEGATIVE_BUTTON_TEXT_RES_ID_KEY");
        this.v0 = bundle.getCharSequence("NEGATIVE_BUTTON_TEXT_KEY");
        this.f1804w0 = bundle.getInt("NEGATIVE_BUTTON_CONTENT_DESCRIPTION_RES_ID_KEY");
        this.f1805x0 = bundle.getCharSequence("NEGATIVE_BUTTON_CONTENT_DESCRIPTION_KEY");
        CharSequence text = this.f1796n0;
        if (text == null) {
            text = C().getResources().getText(this.f1795m0);
        }
        this.f1788C0 = text;
        if (text != null) {
            CharSequence[] charSequenceArrSplit = TextUtils.split(String.valueOf(text), "\n");
            if (charSequenceArrSplit.length > 1) {
                text = charSequenceArrSplit[0];
            }
        } else {
            text = null;
        }
        this.f1789D0 = text;
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final View t(LayoutInflater layoutInflater, ViewGroup viewGroup) {
        View viewInflate = layoutInflater.inflate(this.f1797o0 ? R.layout.mtrl_picker_fullscreen : R.layout.mtrl_picker_dialog, viewGroup);
        Context context = viewInflate.getContext();
        if (this.f1797o0) {
            viewInflate.findViewById(R.id.mtrl_calendar_frame).setLayoutParams(new LinearLayout.LayoutParams(J(context), -2));
        } else {
            viewInflate.findViewById(R.id.mtrl_calendar_main_pane).setLayoutParams(new LinearLayout.LayoutParams(J(context), -1));
        }
        TextView textView = (TextView) viewInflate.findViewById(R.id.mtrl_picker_header_selection_text);
        WeakHashMap weakHashMap = J.f401a;
        textView.setAccessibilityLiveRegion(1);
        this.f1807z0 = (CheckableImageButton) viewInflate.findViewById(R.id.mtrl_picker_header_toggle);
        this.f1806y0 = (TextView) viewInflate.findViewById(R.id.mtrl_picker_title_text);
        this.f1807z0.setTag("TOGGLE_BUTTON_TAG");
        CheckableImageButton checkableImageButton = this.f1807z0;
        StateListDrawable stateListDrawable = new StateListDrawable();
        stateListDrawable.addState(new int[]{android.R.attr.state_checked}, P.e.s(context, R.drawable.material_ic_calendar_black_24dp));
        stateListDrawable.addState(new int[0], P.e.s(context, R.drawable.material_ic_edit_black_24dp));
        checkableImageButton.setImageDrawable(stateListDrawable);
        this.f1807z0.setChecked(this.f1798p0 != 0);
        J.l(this.f1807z0, null);
        CheckableImageButton checkableImageButton2 = this.f1807z0;
        this.f1807z0.setContentDescription(this.f1798p0 == 1 ? checkableImageButton2.getContext().getString(R.string.mtrl_picker_toggle_to_calendar_input_mode) : checkableImageButton2.getContext().getString(R.string.mtrl_picker_toggle_to_text_input_mode));
        this.f1807z0.setOnClickListener(new ViewOnClickListenerC0000a(3, this));
        I();
        throw null;
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m, androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void x(Bundle bundle) {
        super.x(bundle);
        bundle.putInt("OVERRIDE_THEME_RES_ID", this.f1791i0);
        bundle.putParcelable("DATE_SELECTOR_KEY", null);
        b bVar = this.f1793k0;
        a aVar = new a();
        int i2 = a.b;
        int i3 = a.b;
        long j2 = bVar.g.f1814l;
        long j3 = bVar.f1758h.f1814l;
        aVar.f1757a = Long.valueOf(bVar.f1760j.f1814l);
        k kVar = this.f1794l0;
        o oVar = kVar == null ? null : kVar.f1776W;
        if (oVar != null) {
            aVar.f1757a = Long.valueOf(oVar.f1814l);
        }
        Bundle bundle2 = new Bundle();
        bundle2.putParcelable("DEEP_COPY_VALIDATOR_KEY", bVar.f1759i);
        o oVarB = o.b(j2);
        o oVarB2 = o.b(j3);
        d dVar = (d) bundle2.getParcelable("DEEP_COPY_VALIDATOR_KEY");
        Long l2 = aVar.f1757a;
        bundle.putParcelable("CALENDAR_CONSTRAINTS_KEY", new b(oVarB, oVarB2, dVar, l2 == null ? null : o.b(l2.longValue()), bVar.f1761k));
        bundle.putParcelable("DAY_VIEW_DECORATOR_KEY", null);
        bundle.putInt("TITLE_TEXT_RES_ID_KEY", this.f1795m0);
        bundle.putCharSequence("TITLE_TEXT_KEY", this.f1796n0);
        bundle.putInt("INPUT_MODE_KEY", this.f1798p0);
        bundle.putInt("POSITIVE_BUTTON_TEXT_RES_ID_KEY", this.f1799q0);
        bundle.putCharSequence("POSITIVE_BUTTON_TEXT_KEY", this.f1800r0);
        bundle.putInt("POSITIVE_BUTTON_CONTENT_DESCRIPTION_RES_ID_KEY", this.f1801s0);
        bundle.putCharSequence("POSITIVE_BUTTON_CONTENT_DESCRIPTION_KEY", this.f1802t0);
        bundle.putInt("NEGATIVE_BUTTON_TEXT_RES_ID_KEY", this.f1803u0);
        bundle.putCharSequence("NEGATIVE_BUTTON_TEXT_KEY", this.v0);
        bundle.putInt("NEGATIVE_BUTTON_CONTENT_DESCRIPTION_RES_ID_KEY", this.f1804w0);
        bundle.putCharSequence("NEGATIVE_BUTTON_CONTENT_DESCRIPTION_KEY", this.f1805x0);
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m, androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void y() {
        t tVar;
        A.a i0Var;
        A.a i0Var2;
        super.y();
        Dialog dialog = this.f1372c0;
        if (dialog == null) {
            throw new IllegalStateException("DialogFragment " + this + " does not have a Dialog.");
        }
        Window window = dialog.getWindow();
        if (this.f1797o0) {
            window.setLayout(-1, -1);
            window.setBackgroundDrawable(this.A0);
            if (!this.f1787B0) {
                View viewFindViewById = D().findViewById(R.id.fullscreen_header);
                ColorStateList colorStateListF = p015k.c.f(viewFindViewById.getBackground());
                Integer numValueOf = colorStateListF != null ? Integer.valueOf(colorStateListF.getDefaultColor()) : null;
                int i2 = Build.VERSION.SDK_INT;
                boolean z2 = false;
                boolean z3 = numValueOf == null || numValueOf.intValue() == 0;
                int iD = p015k.c.d(window.getContext(), android.R.attr.colorBackground, -16777216);
                if (z3) {
                    numValueOf = Integer.valueOf(iD);
                }
                if (i2 >= 35) {
                    G.a.d(window, false);
                } else if (i2 >= 30) {
                    G.a.c(window, false);
                } else {
                    View decorView = window.getDecorView();
                    decorView.setSystemUiVisibility(decorView.getSystemUiVisibility() | 1792);
                }
                window.getContext();
                int iD2 = i2 < 27 ? C.a.d(p015k.c.d(window.getContext(), android.R.attr.navigationBarColor, -16777216), 128) : 0;
                window.setStatusBarColor(0);
                window.setNavigationBarColor(iD2);
                boolean z4 = p015k.c.g(0) || p015k.c.g(numValueOf.intValue());
                F0.e eVar = new F0.e(window.getDecorView());
                int i3 = Build.VERSION.SDK_INT;
                if (i3 >= 35) {
                    k0 k0Var = new k0(window.getInsetsController(), eVar);
                    k0Var.f = window;
                    i0Var = k0Var;
                } else if (i3 >= 30) {
                    j0 j0Var = new j0(window.getInsetsController(), eVar);
                    j0Var.f = window;
                    i0Var = j0Var;
                } else {
                    i0Var = new i0(window, eVar);
                }
                i0Var.p0(z4);
                boolean zG = p015k.c.g(iD);
                if (p015k.c.g(iD2) || (iD2 == 0 && zG)) {
                    z2 = true;
                }
                F0.e eVar2 = new F0.e(window.getDecorView());
                int i4 = Build.VERSION.SDK_INT;
                if (i4 >= 35) {
                    k0 k0Var2 = new k0(window.getInsetsController(), eVar2);
                    k0Var2.f = window;
                    i0Var2 = k0Var2;
                } else if (i4 >= 30) {
                    j0 j0Var2 = new j0(window.getInsetsController(), eVar2);
                    j0Var2.f = window;
                    i0Var2 = j0Var2;
                } else {
                    i0Var2 = new i0(window, eVar2);
                }
                i0Var2.o0(z2);
                l lVar = new l(viewFindViewById, viewFindViewById.getLayoutParams().height, viewFindViewById.getPaddingTop());
                WeakHashMap weakHashMap = J.f401a;
                B.l(viewFindViewById, lVar);
                this.f1787B0 = true;
            }
        } else {
            window.setLayout(-2, -2);
            int dimensionPixelOffset = C().getResources().getDimensionPixelOffset(R.dimen.mtrl_calendar_dialog_background_inset);
            Rect rect = new Rect(dimensionPixelOffset, dimensionPixelOffset, dimensionPixelOffset, dimensionPixelOffset);
            window.setBackgroundDrawable(new InsetDrawable((Drawable) this.A0, dimensionPixelOffset, dimensionPixelOffset, dimensionPixelOffset, dimensionPixelOffset));
            View decorView2 = window.getDecorView();
            Dialog dialog2 = this.f1372c0;
            if (dialog2 == null) {
                throw new IllegalStateException("DialogFragment " + this + " does not have a Dialog.");
            }
            decorView2.setOnTouchListener(new p038w0.a(dialog2, rect));
        }
        C();
        int i5 = this.f1791i0;
        if (i5 == 0) {
            I();
            throw null;
        }
        I();
        b bVar = this.f1793k0;
        k kVar = new k();
        Bundle bundle = new Bundle();
        bundle.putInt("THEME_RES_ID_KEY", i5);
        bundle.putParcelable("GRID_SELECTOR_KEY", null);
        bundle.putParcelable("CALENDAR_CONSTRAINTS_KEY", bVar);
        bundle.putParcelable("DAY_VIEW_DECORATOR_KEY", null);
        bundle.putParcelable("CURRENT_MONTH_KEY", bVar.f1760j);
        kVar.G(bundle);
        this.f1794l0 = kVar;
        if (this.f1798p0 == 1) {
            tVar = kVar;
            I();
            b bVar2 = this.f1793k0;
            n nVar = new n();
            Bundle bundle2 = new Bundle();
            bundle2.putInt("THEME_RES_ID_KEY", i5);
            bundle2.putParcelable("DATE_SELECTOR_KEY", null);
            bundle2.putParcelable("CALENDAR_CONSTRAINTS_KEY", bVar2);
            nVar.G(bundle2);
            tVar = nVar;
        }
        tVar = kVar;
        this.f1792j0 = tVar;
        this.f1806y0.setText((this.f1798p0 == 1 && C().getResources().getConfiguration().orientation == 2) ? this.f1789D0 : this.f1788C0);
        I();
        throw null;
    }

    @Override // androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m, androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void z() {
        this.f1792j0.f1826T.clear();
        super.z();
    }
}
