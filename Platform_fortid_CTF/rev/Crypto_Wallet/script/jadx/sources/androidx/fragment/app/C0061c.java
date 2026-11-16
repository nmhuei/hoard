package androidx.fragment.app;

import android.os.Parcel;
import android.os.Parcelable;
import java.util.ArrayList;

/* JADX INFO: renamed from: androidx.fragment.app.c, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0061c implements Parcelable {
    public static final Parcelable.Creator<C0061c> CREATOR = new N.h(6);
    public final ArrayList g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final ArrayList f1344h;

    public C0061c(Parcel parcel) {
        this.g = parcel.createStringArrayList();
        this.f1344h = parcel.createTypedArrayList(C0060b.CREATOR);
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeStringList(this.g);
        parcel.writeTypedList(this.f1344h);
    }
}
