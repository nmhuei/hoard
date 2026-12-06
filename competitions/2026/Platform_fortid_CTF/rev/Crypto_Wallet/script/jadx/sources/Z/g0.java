package Z;

import android.os.Parcel;
import android.os.Parcelable;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class g0 implements Parcelable {
    public static final Parcelable.Creator<g0> CREATOR = new N.h(2);
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f750h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int[] f751i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f752j;

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    public final String toString() {
        return "FullSpanItem{mPosition=" + this.g + ", mGapDir=" + this.f750h + ", mHasUnwantedGapAfter=" + this.f752j + ", mGapPerSpan=" + Arrays.toString(this.f751i) + '}';
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeInt(this.g);
        parcel.writeInt(this.f750h);
        parcel.writeInt(this.f752j ? 1 : 0);
        int[] iArr = this.f751i;
        if (iArr == null || iArr.length <= 0) {
            parcel.writeInt(0);
        } else {
            parcel.writeInt(iArr.length);
            parcel.writeIntArray(this.f751i);
        }
    }
}
