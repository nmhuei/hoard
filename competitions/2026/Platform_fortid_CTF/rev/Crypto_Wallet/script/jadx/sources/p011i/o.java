package p011i;

import C.g;
import E.a;
import P.e;
import android.content.Context;
import android.content.Intent;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.view.ActionProvider;
import android.view.ContextMenu;
import android.view.KeyEvent;
import android.view.LayoutInflater;
import android.view.MenuItem;
import android.view.SubMenu;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class o implements a {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public p f2532A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public MenuItem.OnActionExpandListener f2533B;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f2535a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f2536c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f2537d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public CharSequence f2538e;
    public CharSequence f;
    public Intent g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public char f2539h;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public char f2541j;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public Drawable f2543l;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final m f2545n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public E f2546o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public MenuItem.OnMenuItemClickListener f2547p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public CharSequence f2548q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public CharSequence f2549r;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public int f2556y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public View f2557z;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2540i = 4096;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f2542k = 4096;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f2544m = 0;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public ColorStateList f2550s = null;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public PorterDuff.Mode f2551t = null;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f2552u = false;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f2553v = false;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public boolean f2554w = false;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public int f2555x = 16;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public boolean f2534C = false;

    public o(m mVar, int i2, int i3, int i4, int i5, CharSequence charSequence, int i6) {
        this.f2545n = mVar;
        this.f2535a = i3;
        this.b = i2;
        this.f2536c = i4;
        this.f2537d = i5;
        this.f2538e = charSequence;
        this.f2556y = i6;
    }

    public static void c(StringBuilder sb, int i2, int i3, String str) {
        if ((i2 & i3) == i3) {
            sb.append(str);
        }
    }

    @Override // E.a
    public final p a() {
        return this.f2532A;
    }

    @Override // E.a
    public final a b(p pVar) {
        this.f2557z = null;
        this.f2532A = pVar;
        this.f2545n.p(true);
        p pVar2 = this.f2532A;
        if (pVar2 != null) {
            pVar2.f2558a = new g(25, this);
            pVar2.b.setVisibilityListener(pVar2);
        }
        return this;
    }

    @Override // android.view.MenuItem
    public final boolean collapseActionView() {
        if ((this.f2556y & 8) == 0) {
            return false;
        }
        if (this.f2557z == null) {
            return true;
        }
        MenuItem.OnActionExpandListener onActionExpandListener = this.f2533B;
        if (onActionExpandListener == null || onActionExpandListener.onMenuItemActionCollapse(this)) {
            return this.f2545n.d(this);
        }
        return false;
    }

    public final Drawable d(Drawable drawable) {
        if (drawable != null && this.f2554w && (this.f2552u || this.f2553v)) {
            drawable = drawable.mutate();
            if (this.f2552u) {
                drawable.setTintList(this.f2550s);
            }
            if (this.f2553v) {
                drawable.setTintMode(this.f2551t);
            }
            this.f2554w = false;
        }
        return drawable;
    }

    public final boolean e() {
        p pVar;
        if ((this.f2556y & 8) == 0) {
            return false;
        }
        if (this.f2557z == null && (pVar = this.f2532A) != null) {
            this.f2557z = pVar.b.onCreateActionView(this);
        }
        return this.f2557z != null;
    }

    @Override // android.view.MenuItem
    public final boolean expandActionView() {
        if (!e()) {
            return false;
        }
        MenuItem.OnActionExpandListener onActionExpandListener = this.f2533B;
        if (onActionExpandListener == null || onActionExpandListener.onMenuItemActionExpand(this)) {
            return this.f2545n.f(this);
        }
        return false;
    }

    public final boolean f() {
        return (this.f2555x & 32) == 32;
    }

    public final void g(boolean z2) {
        if (z2) {
            this.f2555x |= 32;
        } else {
            this.f2555x &= -33;
        }
    }

    @Override // android.view.MenuItem
    public final ActionProvider getActionProvider() {
        throw new UnsupportedOperationException("This is not supported, use MenuItemCompat.getActionProvider()");
    }

    @Override // android.view.MenuItem
    public final View getActionView() {
        View view = this.f2557z;
        if (view != null) {
            return view;
        }
        p pVar = this.f2532A;
        if (pVar == null) {
            return null;
        }
        View viewOnCreateActionView = pVar.b.onCreateActionView(this);
        this.f2557z = viewOnCreateActionView;
        return viewOnCreateActionView;
    }

    @Override // E.a, android.view.MenuItem
    public final int getAlphabeticModifiers() {
        return this.f2542k;
    }

    @Override // android.view.MenuItem
    public final char getAlphabeticShortcut() {
        return this.f2541j;
    }

    @Override // E.a, android.view.MenuItem
    public final CharSequence getContentDescription() {
        return this.f2548q;
    }

    @Override // android.view.MenuItem
    public final int getGroupId() {
        return this.b;
    }

    @Override // android.view.MenuItem
    public final Drawable getIcon() {
        Drawable drawable = this.f2543l;
        if (drawable != null) {
            return d(drawable);
        }
        int i2 = this.f2544m;
        if (i2 == 0) {
            return null;
        }
        Drawable drawableS = e.s(this.f2545n.f2509a, i2);
        this.f2544m = 0;
        this.f2543l = drawableS;
        return d(drawableS);
    }

    @Override // E.a, android.view.MenuItem
    public final ColorStateList getIconTintList() {
        return this.f2550s;
    }

    @Override // E.a, android.view.MenuItem
    public final PorterDuff.Mode getIconTintMode() {
        return this.f2551t;
    }

    @Override // android.view.MenuItem
    public final Intent getIntent() {
        return this.g;
    }

    @Override // android.view.MenuItem
    public final int getItemId() {
        return this.f2535a;
    }

    @Override // android.view.MenuItem
    public final ContextMenu.ContextMenuInfo getMenuInfo() {
        return null;
    }

    @Override // E.a, android.view.MenuItem
    public final int getNumericModifiers() {
        return this.f2540i;
    }

    @Override // android.view.MenuItem
    public final char getNumericShortcut() {
        return this.f2539h;
    }

    @Override // android.view.MenuItem
    public final int getOrder() {
        return this.f2536c;
    }

    @Override // android.view.MenuItem
    public final SubMenu getSubMenu() {
        return this.f2546o;
    }

    @Override // android.view.MenuItem
    public final CharSequence getTitle() {
        return this.f2538e;
    }

    @Override // android.view.MenuItem
    public final CharSequence getTitleCondensed() {
        CharSequence charSequence = this.f;
        return charSequence != null ? charSequence : this.f2538e;
    }

    @Override // E.a, android.view.MenuItem
    public final CharSequence getTooltipText() {
        return this.f2549r;
    }

    @Override // android.view.MenuItem
    public final boolean hasSubMenu() {
        return this.f2546o != null;
    }

    @Override // android.view.MenuItem
    public final boolean isActionViewExpanded() {
        return this.f2534C;
    }

    @Override // android.view.MenuItem
    public final boolean isCheckable() {
        return (this.f2555x & 1) == 1;
    }

    @Override // android.view.MenuItem
    public final boolean isChecked() {
        return (this.f2555x & 2) == 2;
    }

    @Override // android.view.MenuItem
    public final boolean isEnabled() {
        return (this.f2555x & 16) != 0;
    }

    @Override // android.view.MenuItem
    public final boolean isVisible() {
        p pVar = this.f2532A;
        if (pVar == null || !pVar.b.overridesItemVisibility()) {
            return (this.f2555x & 8) == 0;
        }
        return (this.f2555x & 8) == 0 && this.f2532A.b.isVisible();
    }

    @Override // android.view.MenuItem
    public final MenuItem setActionProvider(ActionProvider actionProvider) {
        throw new UnsupportedOperationException("This is not supported, use MenuItemCompat.setActionProvider()");
    }

    @Override // android.view.MenuItem
    public final MenuItem setActionView(View view) {
        int i2;
        this.f2557z = view;
        this.f2532A = null;
        if (view != null && view.getId() == -1 && (i2 = this.f2535a) > 0) {
            view.setId(i2);
        }
        m mVar = this.f2545n;
        mVar.f2516k = true;
        mVar.p(true);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setAlphabeticShortcut(char c2) {
        if (this.f2541j == c2) {
            return this;
        }
        this.f2541j = Character.toLowerCase(c2);
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setCheckable(boolean z2) {
        int i2 = this.f2555x;
        int i3 = (z2 ? 1 : 0) | (i2 & (-2));
        this.f2555x = i3;
        if (i2 != i3) {
            this.f2545n.p(false);
        }
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setChecked(boolean z2) {
        int i2 = this.f2555x;
        if ((i2 & 4) != 0) {
            m mVar = this.f2545n;
            mVar.getClass();
            ArrayList arrayList = mVar.f;
            int size = arrayList.size();
            mVar.w();
            for (int i3 = 0; i3 < size; i3++) {
                o oVar = (o) arrayList.get(i3);
                if (oVar.b == this.b && (oVar.f2555x & 4) != 0 && oVar.isCheckable()) {
                    boolean z3 = oVar == this;
                    int i4 = oVar.f2555x;
                    int i5 = (z3 ? 2 : 0) | (i4 & (-3));
                    oVar.f2555x = i5;
                    if (i4 != i5) {
                        oVar.f2545n.p(false);
                    }
                }
            }
            mVar.v();
        } else {
            int i6 = (i2 & (-3)) | (z2 ? 2 : 0);
            this.f2555x = i6;
            if (i2 != i6) {
                this.f2545n.p(false);
            }
        }
        return this;
    }

    @Override // android.view.MenuItem
    public final /* bridge */ /* synthetic */ MenuItem setContentDescription(CharSequence charSequence) {
        setContentDescription(charSequence);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setEnabled(boolean z2) {
        if (z2) {
            this.f2555x |= 16;
        } else {
            this.f2555x &= -17;
        }
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setIcon(Drawable drawable) {
        this.f2544m = 0;
        this.f2543l = drawable;
        this.f2554w = true;
        this.f2545n.p(false);
        return this;
    }

    @Override // E.a, android.view.MenuItem
    public final MenuItem setIconTintList(ColorStateList colorStateList) {
        this.f2550s = colorStateList;
        this.f2552u = true;
        this.f2554w = true;
        this.f2545n.p(false);
        return this;
    }

    @Override // E.a, android.view.MenuItem
    public final MenuItem setIconTintMode(PorterDuff.Mode mode) {
        this.f2551t = mode;
        this.f2553v = true;
        this.f2554w = true;
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setIntent(Intent intent) {
        this.g = intent;
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setNumericShortcut(char c2) {
        if (this.f2539h == c2) {
            return this;
        }
        this.f2539h = c2;
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setOnActionExpandListener(MenuItem.OnActionExpandListener onActionExpandListener) {
        this.f2533B = onActionExpandListener;
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setOnMenuItemClickListener(MenuItem.OnMenuItemClickListener onMenuItemClickListener) {
        this.f2547p = onMenuItemClickListener;
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setShortcut(char c2, char c3) {
        this.f2539h = c2;
        this.f2541j = Character.toLowerCase(c3);
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final void setShowAsAction(int i2) {
        int i3 = i2 & 3;
        if (i3 != 0 && i3 != 1 && i3 != 2) {
            throw new IllegalArgumentException("SHOW_AS_ACTION_ALWAYS, SHOW_AS_ACTION_IF_ROOM, and SHOW_AS_ACTION_NEVER are mutually exclusive.");
        }
        this.f2556y = i2;
        m mVar = this.f2545n;
        mVar.f2516k = true;
        mVar.p(true);
    }

    @Override // android.view.MenuItem
    public final MenuItem setShowAsActionFlags(int i2) {
        setShowAsAction(i2);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setTitle(CharSequence charSequence) {
        this.f2538e = charSequence;
        this.f2545n.p(false);
        E e2 = this.f2546o;
        if (e2 != null) {
            e2.setHeaderTitle(charSequence);
        }
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setTitleCondensed(CharSequence charSequence) {
        this.f = charSequence;
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final /* bridge */ /* synthetic */ MenuItem setTooltipText(CharSequence charSequence) {
        setTooltipText(charSequence);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setVisible(boolean z2) {
        int i2 = this.f2555x;
        int i3 = (z2 ? 0 : 8) | (i2 & (-9));
        this.f2555x = i3;
        if (i2 != i3) {
            m mVar = this.f2545n;
            mVar.f2513h = true;
            mVar.p(true);
        }
        return this;
    }

    public final String toString() {
        CharSequence charSequence = this.f2538e;
        if (charSequence != null) {
            return charSequence.toString();
        }
        return null;
    }

    @Override // E.a, android.view.MenuItem
    public final a setContentDescription(CharSequence charSequence) {
        this.f2548q = charSequence;
        this.f2545n.p(false);
        return this;
    }

    @Override // E.a, android.view.MenuItem
    public final a setTooltipText(CharSequence charSequence) {
        this.f2549r = charSequence;
        this.f2545n.p(false);
        return this;
    }

    @Override // E.a, android.view.MenuItem
    public final MenuItem setAlphabeticShortcut(char c2, int i2) {
        if (this.f2541j == c2 && this.f2542k == i2) {
            return this;
        }
        this.f2541j = Character.toLowerCase(c2);
        this.f2542k = KeyEvent.normalizeMetaState(i2);
        this.f2545n.p(false);
        return this;
    }

    @Override // E.a, android.view.MenuItem
    public final MenuItem setNumericShortcut(char c2, int i2) {
        if (this.f2539h == c2 && this.f2540i == i2) {
            return this;
        }
        this.f2539h = c2;
        this.f2540i = KeyEvent.normalizeMetaState(i2);
        this.f2545n.p(false);
        return this;
    }

    @Override // E.a, android.view.MenuItem
    public final MenuItem setShortcut(char c2, char c3, int i2, int i3) {
        this.f2539h = c2;
        this.f2540i = KeyEvent.normalizeMetaState(i2);
        this.f2541j = Character.toLowerCase(c3);
        this.f2542k = KeyEvent.normalizeMetaState(i3);
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setIcon(int i2) {
        this.f2543l = null;
        this.f2544m = i2;
        this.f2554w = true;
        this.f2545n.p(false);
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setTitle(int i2) {
        setTitle(this.f2545n.f2509a.getString(i2));
        return this;
    }

    @Override // android.view.MenuItem
    public final MenuItem setActionView(int i2) {
        int i3;
        Context context = this.f2545n.f2509a;
        View viewInflate = LayoutInflater.from(context).inflate(i2, (ViewGroup) new LinearLayout(context), false);
        this.f2557z = viewInflate;
        this.f2532A = null;
        if (viewInflate != null && viewInflate.getId() == -1 && (i3 = this.f2535a) > 0) {
            viewInflate.setId(i3);
        }
        m mVar = this.f2545n;
        mVar.f2516k = true;
        mVar.p(true);
        return this;
    }
}
