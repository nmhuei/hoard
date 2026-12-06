---
model: claude-opus-4-8[1m]
approach: file-magic + OOXML content-type inspection
outcome: solved — file is a PowerPoint presentation (.pptx); flag boroCTF{pptx}
---

## Notes

Challenge: "Frank sinatra accidentally deleted the file extension... What file extension is it supposed to be?" Flag format boroCTF{file_extension}. Title pun on "Fly Me to the Moon", author "ForeverFlames".

Steps:
1. `file superfile` -> "Microsoft PowerPoint 2007+". Header PK\x03\x04 (ZIP) + [Content_Types].xml = OOXML package.
2. Unzipped: ppt/presentation.xml, ppt/slides/slide1.xml, ppt/slideMasters/, ppt/slideLayouts/, docProps/.
3. [Content_Types].xml main Override: /ppt/presentation.xml -> application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml = the .pptx main type (not template .potx, not show .ppsx).
4. docProps/app.xml Application="Microsoft Office PowerPoint"; slide text "What file type is this? By yours truly ~ ForeverFlames".

Conclusion: true extension = pptx -> flag boroCTF{pptx}.
