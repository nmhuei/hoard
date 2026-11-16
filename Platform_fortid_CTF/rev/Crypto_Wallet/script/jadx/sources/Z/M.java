package Z;

import android.content.Context;
import android.graphics.Rect;
import android.util.AttributeSet;
import android.view.ViewGroup;

/* JADX INFO: loaded from: classes.dex */
public class M extends ViewGroup.MarginLayoutParams {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public a0 f671a;
    public final Rect b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f672c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f673d;

    public M(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        this.b = new Rect();
        this.f672c = true;
        this.f673d = false;
    }

    public M(int i2, int i3) {
        super(i2, i3);
        this.b = new Rect();
        this.f672c = true;
        this.f673d = false;
    }

    public M(ViewGroup.MarginLayoutParams marginLayoutParams) {
        super(marginLayoutParams);
        this.b = new Rect();
        this.f672c = true;
        this.f673d = false;
    }

    public M(ViewGroup.LayoutParams layoutParams) {
        super(layoutParams);
        this.b = new Rect();
        this.f672c = true;
        this.f673d = false;
    }

    public M(M m2) {
        super((ViewGroup.LayoutParams) m2);
        this.b = new Rect();
        this.f672c = true;
        this.f673d = false;
    }
}
