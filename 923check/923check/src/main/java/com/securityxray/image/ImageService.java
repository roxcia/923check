package com.securityxray.image;

import com.securityxray.user.User;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.UUID;

@Service
public class ImageService {
    private final ImageAssetRepository imageAssetRepository;
    private final Path baseDir;

    public ImageService(ImageAssetRepository imageAssetRepository, @Value("${app.storage.base-dir}") String baseDir) throws IOException {
        this.imageAssetRepository = imageAssetRepository;
        this.baseDir = Path.of(baseDir);
        Files.createDirectories(this.baseDir);
    }

    public ImageAsset storeImage(MultipartFile file, User uploader) throws IOException {
        String ext = getExtension(file.getOriginalFilename());
        String storedName = UUID.randomUUID() + (ext.isEmpty() ? "" : "." + ext);
        Path dest = baseDir.resolve(storedName);
        Files.copy(file.getInputStream(), dest, StandardCopyOption.REPLACE_EXISTING);

        ImageAsset asset = new ImageAsset();
        asset.setUploader(uploader);
        asset.setOriginalFilename(file.getOriginalFilename());
        asset.setStoragePath(dest.toString());
        return imageAssetRepository.save(asset);
    }

    private String getExtension(String name) {
        if (name == null) return "";
        int idx = name.lastIndexOf('.')
                ;
        return idx >= 0 ? name.substring(idx + 1) : "";
    }
}

