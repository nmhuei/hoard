package p005d0;

import android.graphics.PointF;
import android.graphics.Rect;
import android.util.Property;
import android.view.View;

/* JADX INFO: renamed from: d0.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0091b extends Property {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2020a;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public /* synthetic */ C0091b(Class cls, String str, int i2) {
        super(cls, str);
        this.f2020a = i2;
    }

    @Override // android.util.Property
    public final Object get(Object obj) {
        switch (this.f2020a) {
            case 0:
                return null;
            case 1:
                return null;
            case 2:
                return null;
            case 3:
                return null;
            case 4:
                return null;
            case 5:
                return Float.valueOf(w.f2073a.w((View) obj));
            default:
                return ((View) obj).getClipBounds();
        }
    }

    @Override // android.util.Property
    public final void set(Object obj, Object obj2) {
        switch (this.f2020a) {
            case 0:
                C0094e c0094e = (C0094e) obj;
                PointF pointF = (PointF) obj2;
                c0094e.getClass();
                c0094e.f2022a = Math.round(pointF.x);
                int iRound = Math.round(pointF.y);
                c0094e.b = iRound;
                int i2 = c0094e.f + 1;
                c0094e.f = i2;
                if (i2 == c0094e.g) {
                    w.a(c0094e.f2025e, c0094e.f2022a, iRound, c0094e.f2023c, c0094e.f2024d);
                    c0094e.f = 0;
                    c0094e.g = 0;
                }
                break;
            case 1:
                C0094e c0094e2 = (C0094e) obj;
                PointF pointF2 = (PointF) obj2;
                c0094e2.getClass();
                c0094e2.f2023c = Math.round(pointF2.x);
                int iRound2 = Math.round(pointF2.y);
                c0094e2.f2024d = iRound2;
                int i3 = c0094e2.g + 1;
                c0094e2.g = i3;
                if (c0094e2.f == i3) {
                    w.a(c0094e2.f2025e, c0094e2.f2022a, c0094e2.b, c0094e2.f2023c, iRound2);
                    c0094e2.f = 0;
                    c0094e2.g = 0;
                }
                break;
            case 2:
                View view = (View) obj;
                PointF pointF3 = (PointF) obj2;
                w.a(view, view.getLeft(), view.getTop(), Math.round(pointF3.x), Math.round(pointF3.y));
                break;
            case 3:
                View view2 = (View) obj;
                PointF pointF4 = (PointF) obj2;
                w.a(view2, Math.round(pointF4.x), Math.round(pointF4.y), view2.getRight(), view2.getBottom());
                break;
            case 4:
                View view3 = (View) obj;
                PointF pointF5 = (PointF) obj2;
                int iRound3 = Math.round(pointF5.x);
                int iRound4 = Math.round(pointF5.y);
                w.a(view3, iRound3, iRound4, view3.getWidth() + iRound3, view3.getHeight() + iRound4);
                break;
            case 5:
                float fFloatValue = ((Float) obj2).floatValue();
                w.f2073a.U((View) obj, fFloatValue);
                break;
            default:
                ((View) obj).setClipBounds((Rect) obj2);
                break;
        }
    }
}
