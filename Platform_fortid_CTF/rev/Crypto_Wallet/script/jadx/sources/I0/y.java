package I0;

import K.J;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.RippleDrawable;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ArrayAdapter;
import android.widget.TextView;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class y extends ArrayAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public ColorStateList f385a;
    public ColorStateList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ z f386c;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public y(z zVar, Context context, int i2, String[] strArr) {
        super(context, i2, strArr);
        this.f386c = zVar;
        a();
    }

    public final void a() {
        ColorStateList colorStateList;
        z zVar = this.f386c;
        ColorStateList colorStateList2 = zVar.f392l;
        ColorStateList colorStateList3 = null;
        if (colorStateList2 != null) {
            int[] iArr = {R.attr.state_pressed};
            colorStateList = new ColorStateList(new int[][]{iArr, new int[0]}, new int[]{colorStateList2.getColorForState(iArr, 0), 0});
        } else {
            colorStateList = null;
        }
        this.b = colorStateList;
        if (zVar.f391k != 0 && zVar.f392l != null) {
            int[] iArr2 = {R.attr.state_hovered, -16842919};
            int[] iArr3 = {R.attr.state_selected, -16842919};
            colorStateList3 = new ColorStateList(new int[][]{iArr3, iArr2, new int[0]}, new int[]{C.a.b(zVar.f392l.getColorForState(iArr3, 0), zVar.f391k), C.a.b(zVar.f392l.getColorForState(iArr2, 0), zVar.f391k), zVar.f391k});
        }
        this.f385a = colorStateList3;
    }

    @Override // android.widget.ArrayAdapter, android.widget.Adapter
    public final View getView(int i2, View view, ViewGroup viewGroup) {
        View view2 = super.getView(i2, view, viewGroup);
        if (view2 instanceof TextView) {
            TextView textView = (TextView) view2;
            z zVar = this.f386c;
            Drawable rippleDrawable = null;
            if (zVar.getText().toString().contentEquals(textView.getText()) && zVar.f391k != 0) {
                ColorDrawable colorDrawable = new ColorDrawable(zVar.f391k);
                if (this.b != null) {
                    colorDrawable.setTintList(this.f385a);
                    rippleDrawable = new RippleDrawable(this.b, colorDrawable, null);
                } else {
                    rippleDrawable = colorDrawable;
                }
            }
            WeakHashMap weakHashMap = J.f401a;
            textView.setBackground(rippleDrawable);
        }
        return view2;
    }
}
