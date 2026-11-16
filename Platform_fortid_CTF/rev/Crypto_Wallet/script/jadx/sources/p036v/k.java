package p036v;

import android.content.Context;
import android.content.res.TypedArray;
import android.util.AttributeSet;

/* JADX INFO: loaded from: classes.dex */
public final class k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3440a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f3441c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float f3442d;

    public final void a(Context context, AttributeSet attributeSet) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, q.f);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i2 = 0; i2 < indexCount; i2++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i2);
            if (index == 1) {
                this.f3441c = typedArrayObtainStyledAttributes.getFloat(index, this.f3441c);
            } else if (index == 0) {
                int i3 = typedArrayObtainStyledAttributes.getInt(index, this.f3440a);
                this.f3440a = i3;
                this.f3440a = m.f3453d[i3];
            } else if (index == 4) {
                this.b = typedArrayObtainStyledAttributes.getInt(index, this.b);
            } else if (index == 3) {
                this.f3442d = typedArrayObtainStyledAttributes.getFloat(index, this.f3442d);
            }
        }
        typedArrayObtainStyledAttributes.recycle();
    }
}
