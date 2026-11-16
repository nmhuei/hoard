package B0;

import android.R;
import android.content.res.ColorStateList;
import p013j.D;
import p015k.c;

/* JADX INFO: loaded from: classes.dex */
public final class a extends D {
    public static final int[][] g = {new int[]{R.attr.state_enabled, R.attr.state_checked}, new int[]{R.attr.state_enabled, -16842912}, new int[]{-16842910, R.attr.state_checked}, new int[]{-16842910, -16842912}};

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public ColorStateList f42e;
    public boolean f;

    private ColorStateList getMaterialThemeColorsTintList() {
        if (this.f42e == null) {
            int iE = c.e(this, com.fortid.cryptowallet.R.attr.colorControlActivated);
            int iE2 = c.e(this, com.fortid.cryptowallet.R.attr.colorOnSurface);
            int iE3 = c.e(this, com.fortid.cryptowallet.R.attr.colorSurface);
            this.f42e = new ColorStateList(g, new int[]{c.h(iE3, iE, 1.0f), c.h(iE3, iE2, 0.54f), c.h(iE3, iE2, 0.38f), c.h(iE3, iE2, 0.38f)});
        }
        return this.f42e;
    }

    @Override // android.widget.TextView, android.view.View
    public final void onAttachedToWindow() {
        super.onAttachedToWindow();
        if (this.f && getButtonTintList() == null) {
            setUseMaterialThemeColors(true);
        }
    }

    public void setUseMaterialThemeColors(boolean z2) {
        this.f = z2;
        if (z2) {
            setButtonTintList(getMaterialThemeColorsTintList());
        } else {
            setButtonTintList(null);
        }
    }
}
