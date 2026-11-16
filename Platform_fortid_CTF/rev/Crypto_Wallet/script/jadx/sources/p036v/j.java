package p036v;

import android.content.Context;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import android.util.SparseIntArray;
import p029r.a;

/* JADX INFO: loaded from: classes.dex */
public final class j {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final SparseIntArray f3436e;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3437a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f3438c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float f3439d;

    static {
        SparseIntArray sparseIntArray = new SparseIntArray();
        f3436e = sparseIntArray;
        sparseIntArray.append(2, 1);
        sparseIntArray.append(4, 2);
        sparseIntArray.append(5, 3);
        sparseIntArray.append(1, 4);
        sparseIntArray.append(0, 5);
        sparseIntArray.append(3, 6);
    }

    public final void a(Context context, AttributeSet attributeSet) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, q.f3460e);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i2 = 0; i2 < indexCount; i2++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i2);
            switch (f3436e.get(index)) {
                case 1:
                    this.f3439d = typedArrayObtainStyledAttributes.getFloat(index, this.f3439d);
                    break;
                case 2:
                    this.b = typedArrayObtainStyledAttributes.getInt(index, this.b);
                    break;
                case 3:
                    if (typedArrayObtainStyledAttributes.peekValue(index).type == 3) {
                        typedArrayObtainStyledAttributes.getString(index);
                    } else {
                        String str = a.f2965a[typedArrayObtainStyledAttributes.getInteger(index, 0)];
                    }
                    break;
                case 4:
                    typedArrayObtainStyledAttributes.getInt(index, 0);
                    break;
                case 5:
                    this.f3437a = m.f(typedArrayObtainStyledAttributes, index, this.f3437a);
                    break;
                case 6:
                    this.f3438c = typedArrayObtainStyledAttributes.getFloat(index, this.f3438c);
                    break;
            }
        }
        typedArrayObtainStyledAttributes.recycle();
    }
}
