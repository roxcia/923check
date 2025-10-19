package com.securityxray.config;

import com.securityxray.organization.Organization;
import com.securityxray.organization.OrganizationRepository;
import com.securityxray.user.User;
import com.securityxray.user.UserRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

@Component
public class DataInitializer implements CommandLineRunner {
    private final OrganizationRepository organizationRepository;
    private final UserRepository userRepository;

    public DataInitializer(OrganizationRepository organizationRepository, UserRepository userRepository) {
        this.organizationRepository = organizationRepository;
        this.userRepository = userRepository;
    }

    @Override
    public void run(String... args) throws Exception {
        // 创建默认用户
        if (!userRepository.existsByUsername("admin")) {
            User admin = new User();
            admin.setUsername("admin");
            admin.setDisplayName("管理员");
            admin.setPasswordHash("$2a$10$dummy.hash.for.admin");
            userRepository.save(admin);
            System.out.println("已创建管理员用户");
        }

        if (!userRepository.existsByUsername("test_user")) {
            User testUser = new User();
            testUser.setUsername("test_user");
            testUser.setDisplayName("测试用户");
            testUser.setPasswordHash("$2a$10$dummy.hash.for.testing");
            userRepository.save(testUser);
            System.out.println("已创建测试用户");
        }

        // 创建机构编码1
        if (!organizationRepository.existsByCode("1")) {
            Organization org1 = new Organization();
            org1.setCode("1");
            org1.setName("机构1");
            organizationRepository.save(org1);
            System.out.println("已创建机构编码1");
        }

        // 创建机构编码2
        if (!organizationRepository.existsByCode("2")) {
            Organization org2 = new Organization();
            org2.setCode("2");
            org2.setName("机构2");
            organizationRepository.save(org2);
            System.out.println("已创建机构编码2");
        }
    }
}
