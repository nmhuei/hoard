package p011i;

import X.d;
import android.content.Context;
import android.graphics.drawable.Drawable;
import android.view.MenuItem;
import android.view.SubMenu;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public final class E extends m implements SubMenu {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public final o f2454A;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final m f2455z;

    public E(Context context, m mVar, o oVar) {
        super(context);
        this.f2455z = mVar;
        this.f2454A = oVar;
    }

    @Override // p011i.m
    public final boolean d(o oVar) {
        return this.f2455z.d(oVar);
    }

    @Override // p011i.m
    public final boolean e(m mVar, MenuItem menuItem) {
        return super.e(mVar, menuItem) || this.f2455z.e(mVar, menuItem);
    }

    @Override // p011i.m
    public final boolean f(o oVar) {
        return this.f2455z.f(oVar);
    }

    @Override // android.view.SubMenu
    public final MenuItem getItem() {
        return this.f2454A;
    }

    @Override // p011i.m
    public final String j() {
        o oVar = this.f2454A;
        int i2 = oVar != null ? oVar.f2535a : 0;
        if (i2 == 0) {
            return null;
        }
        return d.d("android:menu:actionviewstates:", i2);
    }

    @Override // p011i.m
    public final m k() {
        return this.f2455z.k();
    }

    @Override // p011i.m
    public final boolean m() {
        return this.f2455z.m();
    }

    @Override // p011i.m
    public final boolean n() {
        return this.f2455z.n();
    }

    @Override // p011i.m
    public final boolean o() {
        return this.f2455z.o();
    }

    @Override // p011i.m, android.view.Menu
    public final void setGroupDividerEnabled(boolean z2) {
        this.f2455z.setGroupDividerEnabled(z2);
    }

    @Override // android.view.SubMenu
    public final SubMenu setHeaderIcon(Drawable drawable) {
        u(0, null, 0, drawable, null);
        return this;
    }

    @Override // android.view.SubMenu
    public final SubMenu setHeaderTitle(CharSequence charSequence) {
        u(0, charSequence, 0, null, null);
        return this;
    }

    @Override // android.view.SubMenu
    public final SubMenu setHeaderView(View view) {
        u(0, null, 0, null, view);
        return this;
    }

    @Override // android.view.SubMenu
    public final SubMenu setIcon(Drawable drawable) {
        this.f2454A.setIcon(drawable);
        return this;
    }

    @Override // p011i.m, android.view.Menu
    public final void setQwertyMode(boolean z2) {
        this.f2455z.setQwertyMode(z2);
    }

    @Override // android.view.SubMenu
    public final SubMenu setHeaderIcon(int i2) {
        u(0, null, i2, null, null);
        return this;
    }

    @Override // android.view.SubMenu
    public final SubMenu setHeaderTitle(int i2) {
        u(i2, null, 0, null, null);
        return this;
    }

    @Override // android.view.SubMenu
    public final SubMenu setIcon(int i2) {
        this.f2454A.setIcon(i2);
        return this;
    }
}
