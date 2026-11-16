package p036v;

import android.content.Context;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import android.util.SparseIntArray;

/* JADX INFO: loaded from: classes.dex */
public final class l {

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public static final SparseIntArray f3443m;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public float f3444a;
    public float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f3445c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float f3446d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float f3447e;
    public float f;
    public float g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public float f3448h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f3449i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public float f3450j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f3451k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public float f3452l;

    static {
        SparseIntArray sparseIntArray = new SparseIntArray();
        f3443m = sparseIntArray;
        sparseIntArray.append(6, 1);
        sparseIntArray.append(7, 2);
        sparseIntArray.append(8, 3);
        sparseIntArray.append(4, 4);
        sparseIntArray.append(5, 5);
        sparseIntArray.append(0, 6);
        sparseIntArray.append(1, 7);
        sparseIntArray.append(2, 8);
        sparseIntArray.append(3, 9);
        sparseIntArray.append(9, 10);
        sparseIntArray.append(10, 11);
    }

    public final void a(Context context, AttributeSet attributeSet) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, q.f3461h);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i2 = 0; i2 < indexCount; i2++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i2);
            switch (f3443m.get(index)) {
                case 1:
                    this.f3444a = typedArrayObtainStyledAttributes.getFloat(index, this.f3444a);
                    break;
                case 2:
                    this.b = typedArrayObtainStyledAttributes.getFloat(index, this.b);
                    break;
                case 3:
                    this.f3445c = typedArrayObtainStyledAttributes.getFloat(index, this.f3445c);
                    break;
                case 4:
                    this.f3446d = typedArrayObtainStyledAttributes.getFloat(index, this.f3446d);
                    break;
                case 5:
                    this.f3447e = typedArrayObtainStyledAttributes.getFloat(index, this.f3447e);
                    break;
                case 6:
                    this.f = typedArrayObtainStyledAttributes.getDimension(index, this.f);
                    break;
                case 7:
                    this.g = typedArrayObtainStyledAttributes.getDimension(index, this.g);
                    break;
                case 8:
                    this.f3448h = typedArrayObtainStyledAttributes.getDimension(index, this.f3448h);
                    break;
                case 9:
                    this.f3449i = typedArrayObtainStyledAttributes.getDimension(index, this.f3449i);
                    break;
                case 10:
                    this.f3450j = typedArrayObtainStyledAttributes.getDimension(index, this.f3450j);
                    break;
                case 11:
                    this.f3451k = true;
                    this.f3452l = typedArrayObtainStyledAttributes.getDimension(index, this.f3452l);
                    break;
            }
        }
        typedArrayObtainStyledAttributes.recycle();
    }
}
