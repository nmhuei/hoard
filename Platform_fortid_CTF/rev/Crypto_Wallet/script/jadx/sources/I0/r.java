package I0;

import K.C0018j;
import android.content.res.TypedArray;
import android.util.SparseArray;

/* JADX INFO: loaded from: classes.dex */
public final class r {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final SparseArray f329a = new SparseArray();
    public final s b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f330c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f331d;

    public r(s sVar, C0018j c0018j) {
        this.b = sVar;
        TypedArray typedArray = (TypedArray) c0018j.f460c;
        this.f330c = typedArray.getResourceId(28, 0);
        this.f331d = typedArray.getResourceId(52, 0);
    }
}
